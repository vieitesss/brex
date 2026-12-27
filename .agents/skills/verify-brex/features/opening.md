# Opening

`brex` opens the app window on the last session, as a launcher does. Flags name another session or
one of its tabs. When Rex can't be reached, the window says why and offers to try again.

## Sub-features

- `open-last` opens the session a window most recently opened or switched to.
- `open-picker` shows the session picker when there is no last session, or it has ended.
- `open-named` opens the session, and the tab, given with `-s` and `-w`.
- `open-error` names a wrong flag, session or tab on stderr, without showing a window.
- `open-problem` shows what went wrong when Rex can't be reached. Enter tries again, Escape closes.
- `open-app-id` keeps the app ID `brex`, whatever the session, so desktops find its icon.

## How to get to it (user POV)

- Choose brex in the launcher, which runs `brex`.
- Run `brex`, `brex -s NAME` or `brex -s NAME -w TAB`.
- Stop the Rex server before opening brex, or while its window is open.

## Driving it with drive

Preconditions:

- The baseline.

- **Named.** Run `$d open -s beta`, then `$d title` and `$d app-id`. The title names `beta`; the app ID is `brex`.
- **Last.** Run `$d close` and `$d open`. The title names `beta`. Switch to `gamma` with the picker, run `$d close` and `$d open` again. It names `gamma`.
- **Last one ended.** Run `$d close`, `$d rex kill gamma` and `$d open`. The title is `brex` and `$d shot ended` shows the picker. Run `$d close`.
- **Wrong names.** Run `$d log opening cli -s nope`, `$d log opening cli -s alpha -w 9`, `$d log opening cli alpha` and `$d log opening cli -w 1`. The first two exit 1, the others 2, each saying why.
- **Rex stops.** Run `$d open -s alpha`, then `$d server stop`, then `$d shot problem`. The window stays open and shows `Can't reach Rex`.
- **Try again.** Press Return and look again: still the problem. Run `$d server start`, then `$d key -k Return` and `$d shot retried`. The private server forgets its sessions, so it shows the empty picker.
- **Rex not running.** Run `$d close`, `$d server stop` and `$d open`. The title is `brex` and `$d shot not-running` shows the problem. Run `$d key -k Escape`, then `$d title`. It says brex is not running.

## Gotchas

- `$d server stop` ends every session of the instance. Do these steps last.
- `$d stderr` isn't empty here: brex also prints each connection problem.
