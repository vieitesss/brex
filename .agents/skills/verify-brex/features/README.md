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
- Coordinates are window points in the 1000x700 window. Tab bar: y 12, `+` at x 984. Picker rows:
  y 60, 88, 116, and so on by 28.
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
`Sub-features`, `How to get to it (user POV)`, `Driving it with drive`, `Gotchas`. Keep implementation
details out.

## Features

- [Session picker](./session-picker.md): open, filter, create and switch sessions.
- [Tabs](./tabs.md): open, switch and close tabs with keys and the tab bar.
- [Blocks](./blocks.md): split, move focus, zoom and close.
- [Terminal](./terminal.md): typing, scrolling, the scrollbar, copy and paste.
- [Opening](./opening.md): the last session, flags, errors, and Rex not running.

Not mapped yet: resizing the window (the mouse assumes 1000x700), resizing blocks, sending keys,
`session.select`, and other clients calling `client.perform`.
