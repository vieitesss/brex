# brex verification map

The maintained source for checking what a brex user can do. Read this first, then follow the file for
the feature. `$d` is `.agents/skills/verify-brex/scripts/drive`, run from the repo root.

## Baseline preconditions

- `$d up` exited 0, and `$d doctor` says `ok` on every line.
- `$d new alpha`, `$d new beta` and `$d new gamma` created three sessions, in that order.
- No window is open unless the feature says so.
- Never drive an instance this run didn't start. For work in parallel, give each its own `RUN`.

## Driving conventions

- `$d key` takes `wtype` arguments. Release modifiers in the same command.
- Coordinates are output points on the hidden screen, which starts at 1000x700 (the same as
  window points while the window fills it). Tab bar: 26 points tall (32 in the Comfortable density), so y 12 is on it; `+` 16 points in from the right edge.
  Picker: a panel 500 points wide in the middle (520 Comfortable). On the 1000 wide screen, click at
  x 500; rows are centred on y 98, 125, 152, and so on by 27 (Comfortable: 115, 149, 183, by 34).
- `$d title` is the quickest check: `PROGRAM — SESSION · tab N/M · block N/M`. In the picker with no
  session open it is `brex`.
- The commands wait briefly for the window. If a result looks one step behind, ask again before
  calling it a failure.

## Proof and skip reporting

- Capture the action and the resulting state, from the window and from Rex.
- Name the feature ID and entry point in the evidence.
- Report a path you couldn't reach, with the command and the reason. Don't count it as verified
  because another entry point worked.

## Feature entry contract

Each file has an H1 title, one paragraph on what the user sees, and four H2 sections in this order:
`Sub-features`, `How to get to it (user POV)`, `Driving it with drive`, `Gotchas`. A `Can't reach`
section may follow when something can't be driven. Keep implementation details out.

## Features

- [Session picker](./session-picker.md): open, filter, create and switch sessions.
- [Tabs](./tabs.md): open, switch and close tabs with keys and the tab bar.
- [Blocks](./blocks.md): split, move focus, zoom and close.
- [Closing](./closing.md): asking before a close, and what closing the last tab does.
- [Settings menu](./settings-menu.md): every setting, changed at once.
- [Terminal](./terminal.md): typing, scrolling, the scrollbar, copy and paste.
- [Paths](./paths.md): label the paths on screen and choose one.
- [Opening](./opening.md): the last session, flags, errors, and Rex not running.

Not mapped yet: resizing the window, sending keys, `session.select`, and other clients calling
`client.perform`.
