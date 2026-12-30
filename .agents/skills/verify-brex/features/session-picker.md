# Session picker

The picker is a panel with a field and one line a session, the chosen one framed and the shown one
checked, over the dimmed session or alone in the window. The user types to filter it, then opens a
session or creates one with the typed name, offered as `New session` under a line. It is the first screen when there is no last session, and it also opens over a
session to switch to another. When a shown session ends, the window normally moves to another session instead
of returning here.

## Sub-features

- `picker-start` shows the picker when there is no last session.
- `picker-empty` shows a hint when there are no sessions.
- `picker-filter` narrows the list as the user types, ignoring case.
- `picker-open` opens the highlighted or clicked session in the same window.
- `picker-create` creates a session with the typed name and opens it.
- `picker-switch` opens over a session and changes the window to another.
- `picker-cancel` closes without changing anything.
- `picker-live` follows sessions that others create or end.
- `picker-return` stays or comes back when a shown session brex just created ends, ends under the open picker, or creating a session is refused.

## How to get to it (user POV)

- Run `brex` when it has never shown a session, or its last one ended.
- Press ctrl+shift+s in a window that shows a session.
- End a session the window shows that brex created less than two seconds ago, or end the shown session while the picker is open over it.

## Driving it with drive

Preconditions:

- The baseline: sessions `alpha`, `beta` and `gamma`, and no window open.
- For `picker-empty`, a fresh instance with no sessions.

- **Empty.** On the fresh instance, run `$d open` and `$d shot empty`. The title is `brex` and the picture shows `Type a name to create a session.`
- **Start.** Run `$d open` and `$d shot start`. The title is `brex`; the rows are `alpha` (highlighted), `beta`, `gamma`.
- **Open with keys.** Run `$d key -k Down -k Return`, then `$d title`. It names `beta`.
- **Switch by filter.** Run `$d key -M ctrl -M shift -k s -m shift -m ctrl`, `$d key GA`, `$d shot filter`. The picture shows `gamma` (highlighted) and, under a line, `New session`. Run `$d key -k Return`, then `$d title`. It names `gamma`.
- **Switch by click.** Run `$d key -M ctrl -M shift -k s -m shift -m ctrl`, then `$d click 500 98`, then `$d title`. It names `alpha`.
- **Cancel.** Open the picker with ctrl+shift+s again, then run `$d key -k Escape` and `$d title`. It still names `alpha`.
- **Live list.** Open the picker again and run `$d new omega`, then `$d shot live`. An `omega` row appeared without a key press. Run `$d rex kill omega` and `$d shot live-gone`. The row is gone. Press Escape.
- **Create.** Open the picker again and run `$d key delta -k Return`, then `$d title` and `$d rex ls`. The title names `delta`, and Rex lists it.
- **Return.** Run `$d rex kill delta`, then `$d title`. It names `alpha`, the latest session shown before it that Rex still has, and `$d rex ls` no longer lists `delta`. Run `$d rex kill alpha`, then `$d title`; it names `gamma`, the session shown before `alpha` in this window.
- **Picker stays when its session ends.** Open the picker with ctrl+shift+s, type `x`, then run `$d rex kill beta`. The title is still `brex` and the typed text remains. Press Escape; `$d title` says brex is not running, with nothing on stderr.

## Gotchas

- Escape closes the picker when a session is behind it, but closes the whole window when none is.
- A session the shown one ends into is the latest session shown earlier in this window that Rex still has, else the next one in Rex's order wrapping around, else a new session Rex names. The window keeps the order it showed sessions in, each once, latest last; a session that ended leaves it even if Rex still has a detached block. A return through the picker keeps the order.
- Keys, text, and paste typed as brex opens the next session by itself are thrown away until the new session is on screen plus 300 ms. A key held through the change does not repeat into the new session, and releasing it leaves no modifier stuck. Resize, focus, closing the window, and the pointer still work during that time; user switches and the picker are unchanged.
- Enter opens the first match. To create `be` while `beta` exists, move down to `New session` first; it shows `Enter` while chosen.
- A name that matches a session exactly, including case, has no `New session` row.

## Can't reach

- A refusal of a chosen session can't be forced live: a killed session leaves the list before the
  next key arrives, and the private server accepts a chosen session before it can refuse. The
  fake-server tests in `src/window/window.blood` ("a refused choice in the app-window picker drops the rest of
  the batch" and "a refused choice in the overlay keeps the old session and shows the refusal")
  prove it. Report it as not reached.
- Keys sent to a stopped brex are lost. Check `$d title` first.
- Run `$d rex` in the foreground.
