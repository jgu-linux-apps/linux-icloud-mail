"""Ctrl+Q toggles read / unread (main and message window) and never quits. Offline: the cache is
seeded here and real key presses go through Mutter's RemoteDesktop API (headless gnome-shell).
Run it with a private XDG_CONFIG_HOME / XDG_CACHE_HOME (see seed())."""
import os
import time

from gi.repository import Adw, Gio, GLib

SHOTS = os.environ.get("LIM_SHOTS", "/tmp/shots")
RD = "org.gnome.Mutter.RemoteDesktop"


def log(*a):
    print("DRIVER:", *a, flush=True)


def seed(app):
    from linux_icloud_mail import mailparse
    from linux_icloud_mail.backend import Backend
    from linux_icloud_mail.cache import Cache
    c = Cache("jaro@icloud.com")
    with open(os.environ["LIM_TEST_HTML"]) as f:
        html = f.read()
    for uid, (name, body) in enumerate((("Plain", None), ("Kowalska", html), ("Centrum", html)), 1):
        c.db.execute("INSERT INTO messages VALUES('INBOX',?,'\\Seen',?,900,?,'a@example.pl','jaro@icloud.com','',"
                     "'Zrealizowano zamówienie','<%d@x>','Informujemy, że zamówienie zostało zrealizowane.',0)" % uid,
                     (uid, int(time.time()) - 86400 * 9 + uid, name))
        ctype = "text/html" if body else "text/plain"
        raw = "Subject: x\r\nContent-Type: %s; charset=utf-8\r\n\r\n%s" % (
            ctype, body or "Zwykły tekst\r\nhttps://example.pl\r\n> cytat")
        c.put_body("INBOX", uid, raw.encode())
    c.db.close()

    def fetch_body(self, folder, uid, size, done, error=None):
        GLib.idle_add(lambda: (done(mailparse.parse_full(self.cache.get_body(folder, uid))), False)[1])
    Backend.fetch_body = fetch_body
    Backend.set_flag = lambda self, folder, uids, flag, add: log("server flag", uids, flag, add)


class Keys:
    def __init__(self):
        self.bus = Gio.bus_get_sync(Gio.BusType.SESSION, None)
        self.path = self.call("/org/gnome/Mutter/RemoteDesktop", RD, "CreateSession", None)[0]
        self.call(self.path, RD + ".Session", "Start", None)

    def call(self, path, iface, method, args):
        return self.bus.call_sync(RD, path, iface, method, args, None, 0, 3000, None).unpack()

    def ctrl(self, code):   # evdev key codes
        self.press(29, code)

    def press(self, *codes):
        for k, down in [(c, True) for c in codes] + [(c, False) for c in reversed(codes)]:
            self.call(self.path, RD + ".Session", "NotifyKeyboardKeycode", GLib.Variant("(ub)", (k, down)))


def shot(win, name):
    from gi.repository import Gtk
    s = Gtk.Snapshot()
    Gtk.WidgetPaintable.new(win).snapshot(s, win.get_width(), win.get_height())
    win.get_renderer().render_texture(s.to_node(), None).save_to_png(os.path.join(SHOTS, name + ".png"))


def run(app):
    seed(app)
    Adw.StyleManager.get_default().set_color_scheme(Adw.ColorScheme.FORCE_DARK)
    app.start_main("jaro@icloud.com", "x", False)
    if app.login:
        app.login.destroy()
        app.login = None

    def steps():
        w = app.win
        w.maximize()
        yield 1500
        keys = Keys()
        if not w.is_active():
            keys.press(1)       # Escape: a fresh GNOME session starts in the overview
            yield 1000
        w.present()
        w.sel.select_item(0, True)
        yield 2500
        it = w.selected_items()[0]
        log("selected", it.row.from_name, "| seen", it.row.seen, "| active", w.is_active())
        shot(w, "html")
        for n, focus in enumerate((w.listview, w.reader.web, w.listview)):
            focus.grab_focus()
            before = it.row.seen
            keys.ctrl(16)
            yield 900
            log("Ctrl+Q main", n, before, "->", it.row.seen, "OK" if before != it.row.seen else "FAIL")
        w.sel.select_item(2, True)
        yield 1500
        shot(w, "plain")
        w.listview.emit("activate", 1)
        yield 2500
        mw = [x for x in app.get_windows() if type(x).__name__ == "MessageWindow"][0]
        before = mw.item.row.seen
        keys.ctrl(16)
        yield 900
        log("Ctrl+Q message window", before, "->", mw.item.row.seen, "OK" if before != mw.item.row.seen else "FAIL")
        app.compose()
        yield 1500
        keys.ctrl(16)
        yield 900
        log("composer after Ctrl+Q: windows", sorted(type(x).__name__ for x in app.get_windows()))
        app.quit()

    g = steps()

    def nxt():
        try:
            GLib.timeout_add(next(g), nxt)
        except StopIteration:
            pass
        except Exception:
            import traceback
            traceback.print_exc()
            os._exit(1)
        return False
    nxt()
