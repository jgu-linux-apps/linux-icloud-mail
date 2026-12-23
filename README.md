# Linux iCloud Mail

**Version 1.0.1 (2026-12-23)**

A fast, native iCloud Mail client for Ubuntu, built with GTK 4 and libadwaita.
Instead of wrapping the heavy icloud.com web app, it talks to iCloud Mail
directly over IMAP/SMTP, so it starts instantly and stays responsive even with
very large mailboxes.

## Features

- Native GTK 4 / libadwaita window: mailboxes sidebar, message list, reader
- Double-click (or Enter) opens a message in its own window with all actions
- Instant start: message headers are cached locally, only changes are fetched
- Recent messages are prefetched in the background, so most open instantly
- Push for new mail (IMAP IDLE), no polling delay
- Desktop notifications for new mail; clicking one opens the message and marks it as read
- Buttons on new-mail notifications: **Mark as Read**, **Archive**, **Delete** (moves to Trash), without opening the window
- Notifications disappear automatically when the message is read, moved or deleted (also on iPhone / icloud.com)
- Tray icon; closing the window minimizes the app to the tray
- Right-click the tray icon → **Quit** to close the app
- Unread counter on the tray icon and on the Ubuntu Dock icon
- Light / dark theme that follows the system setting automatically
- App icon with a light and a dark version that switches with the system theme (dock, app grid, tray, window)
- Optional dark rendering of message content in dark mode (one click shows the original colors)
- Mailboxes: Inbox, Flagged (smart mailbox), Drafts, Sent, Junk, Trash, Archive and your own folders (including subfolders)
- Create, rename and delete folders; mark all as read; empty Trash or Junk
- Reply, Reply All, Forward (attachments are forwarded too)
- Rich-text composer: bold, italic, underline, strikethrough, lists, quote levels, links, text size
- Signature and multiple "From" addresses (iCloud aliases, custom domains)
- Replies automatically use the alias the message was sent to (like iCloud.com), also for Bcc and mailing lists
- Aliases are detected automatically from incoming mail and from your Sent folder, no manual setup needed
- Contact autocomplete based on your mail history
- Attachments: open, save, "Download All" straight to the Downloads folder; add them with a button or by dragging files onto the composer
- Drafts: save manually (Ctrl+S), autosave every minute, continue editing from the Drafts folder
- Flag / unflag, mark read / unread, move, archive, junk / not junk, delete
- **Undo** for delete, archive, junk and move: the action reaches iCloud only after the 5-second Undo toast
- **Unsubscribe** bar for mailing lists (List-Unsubscribe): one-click (RFC 8058), by e-mail or on the sender's page, always after a confirmation
- **Calendar invitations** (.ics): a bar with what / when / where; **Add to Calendar** opens Linux iCloud Calendar with the event filled in
- Drag & drop messages onto a folder in the sidebar to move them
- Multi-selection (Ctrl / Shift + click) with bulk actions
- Right-click menu on messages with the 3 most recently used folders for "Move to…"
- Instant local filtering while typing in search; press Enter for full-text search on the server
- Filters: all, unread, flagged, with attachments
- Group by sender: one row per sender with a message counter; expand to see the rest, "Select All from Sender" for bulk actions
- Remote images blocked by default for privacy (one-click load, or allow always in Preferences)
- Safe message rendering: scripts never run, links open in your browser
- Print, save as .eml, view source, zoom
- Can be the default mail app (mailto: links open the composer, including attachments sent by "Share → E-mail" in other apps)
- Keyboard shortcuts (Ctrl+Q marks as read / unread, Ctrl+N, Ctrl+R, Ctrl+Shift+R, Ctrl+Shift+F, Delete, F5, Ctrl+F, …)
- Optional autostart, hidden in the tray
- Password stored in the GNOME keyring (libsecret)
- English and Polish UI (Polish when the system language is Polish)

## Changes

- **1.0.1** – dark Aurora is easier to read: messages are shown on a solid deep navy page with brighter text and links (on some computers HTML mail was covered by a grey veil), and previews, dates and secondary header text are brighter. **Ctrl+Q** now marks the message as read / unread instead of quitting the app (Ctrl+Shift+U still works too); quit from the menu or the tray icon.
- **1.0.0** – first stable release: it collects the fixes from 0.3.5–0.3.7 (clean previews of HTML-only mail, message content that follows the Aurora theme in light and dark mode).
- **0.3.7** – dark Aurora: light grey page backgrounds of HTML mail (e.g. the outer area of Allegro messages) are now made transparent too, not only white ones, so the whole message sits on the theme's navy.
- **0.3.6** – with the Aurora theme the message content follows the theme: plain-text mail uses the theme's text, link and quote colours on the window's gradient, and in dark mode the white page and card backgrounds of HTML mail become transparent, so darkened messages sit on the navy aurora instead of a grey sheet. Switching the theme redraws the open message.
- **0.3.5** – message previews of HTML-only mail (e.g. Allegro) no longer show leftover HTML like `<!--[if (`: comments, `<head>`/`<style>` blocks and tags cut off by the 3 KB preview limit are removed, and previews already saved this way are cleaned on load.
- **0.3.4** – message previews in the list and in notifications no longer show `=C5=9B`-style codes for some messages (single-part quoted-printable or base64 mail): the body encoding is now read when fetching headers, and previews already saved with these codes are decoded on load.
- **0.3.3** – "Share → E-mail" from other apps (e.g. Linux iCloud Photos): files from the mailto: link (`attach=` / `attachment=`, `file://` URI or plain path, several at once) are added to the new message, and only the new-message window opens in front – the main window no longer pops up instead of it.
- **0.3.2** – new dark-mode app icon in the series style: the app's own symbol on a deep navy tile, the same as the other apps of the series.
- **0.3.0** – new **Aurora** theme (menu → Theme): pastel glass in light mode, an aurora glow on deep navy in dark mode – it follows the system light/dark setting by itself; violet → cyan gradient on the selected folder and message and on the main buttons, a soft glow when hovering rows, and a more see-through folder sidebar. *System* keeps the standard look. Project link in About and in the package now points to GitHub.
- **0.2.0** – Undo (5 s) for delete, archive, junk and move; Unsubscribe bar for mailing lists; Mark as Read / Archive / Delete buttons on notifications; calendar invitation bar with Add to Calendar (Linux iCloud Calendar 0.1.6 or newer, otherwise the default calendar app); clicking a notification removes it also when it was shown before the app was restarted or updated
- **0.1.12** – fix: a deleted or moved message no longer comes back in the list as an empty entry that cannot be opened ("message not found"); a folder refresh that ran while the delete was still waiting for the server re-added it. A message that is no longer on the server now disappears from the list as soon as you try to open it. Delete right after start (before the folder list has loaded, or when offline) no longer offers a permanent delete: the app remembers which folder is Trash between runs, and otherwise loads the folders first and then moves the message to Trash.
- **0.1.11** – license: the app is now published under the Freeware License (No Modifications), see `LICENSE`; free to use and share unmodified, modification is not permitted. No other changes in the app.
- **0.1.10** – no changes in the app: the repository now keeps the source code in `src/`, and the `.deb` is published on the GitHub Releases page (built by GitHub Actions for every version tag); README: installation from Releases, building from source
- **0.1.9** – group messages by sender (filter menu → Group by Sender)
- **0.1.8** – credits "Created by: JGu / Supported by Claude" in About and in the sidebar
- **0.1.7** – double-click / Enter opens a message in a separate window; remote images in quoted text are blocked in the composer too
- **0.1.6** – clicked notifications are removed from GNOME and the message is marked as read (tray / dock counter updates); notifications also vanish when a message is read, moved or deleted anywhere
- **0.1.5** – clicking a GNOME notification now opens that message (also from the tray / another folder)
- **0.1.4** – "Download All" saves directly to Downloads (no folder dialog) with an "Open Folder" button; fixed national-character file names and sizes of attachments in large messages
- **0.1.3** – alias detection also from the To/Cc field and from Received headers (no setup needed)
- **0.1.2** – "From" field always visible in the composer; names with national characters or emoji shown correctly in To/Cc
- **0.1.1** – reply from the alias the message was sent to; automatic alias detection
- **0.1.0** – first release

## Requirements

- Ubuntu 24.04 or newer (tested for Ubuntu 26.10 / GNOME)
- For the tray icon: the **Ubuntu AppIndicators** extension (enabled by default on Ubuntu)

## Installation

Download the newest `linux-icloud-mail_<version>_all.deb` from the [Releases page](https://github.com/jgu-linux-apps/linux-icloud-mail/releases/latest) and install it:

```bash
sudo apt install ./linux-icloud-mail_<version>_all.deb
```

Start **Linux iCloud Mail** from the app grid, or run `linux-icloud-mail` in a
terminal (closing the terminal does not close the app).

Uninstall:

```bash
sudo apt remove linux-icloud-mail
```

## Building from source

The source code is in the `src/` folder of this repository; the `.deb` packages are not kept in git but attached to [GitHub Releases](https://github.com/jgu-linux-apps/linux-icloud-mail/releases). Inside `src/`, `bash build_deb.sh` builds `dist/linux-icloud-mail_<version>_all.deb` (the version comes from `VERSION` in `linux_icloud_mail/__init__.py`). Pushing a tag `vX.Y.Z` with the same version makes GitHub Actions (`.github/workflows/release.yml`) build the package and publish the release.

## First sign-in (app-specific password)

iCloud mail apps need an **app-specific password**, not your Apple ID password:

1. Go to <https://account.apple.com> and sign in.
2. Open **Sign-In and Security → App-Specific Passwords**.
3. Create a new password (for example "Linux Mail") and copy it.
4. In Linux iCloud Mail enter your **@icloud.com** address and paste the password.

## Settings

Main menu → **Preferences**: notifications, autostart, close to tray, when to
mark messages as read, remote content, dark message content, rich-text
composing, your name, extra "From" addresses, signature, clearing the local
cache and signing out.

## Data and privacy

- Connects only to Apple's servers: `imap.mail.me.com` (993, TLS) and `smtp.mail.me.com` (587, STARTTLS).
- Local cache: `~/.cache/linux-icloud-mail/` (headers and up to 400 MB of recently read messages).
- Settings: `~/.config/linux-icloud-mail/settings.json`.
- Signing out removes the password and the local cache.

## License

Free of charge for everyone to use. Modifying the software and distributing
modified versions is not permitted. See [LICENSE](LICENSE).

iCloud is a trademark of Apple Inc. This project is not affiliated with Apple.

Created by: JGu  
Supported by Claude
