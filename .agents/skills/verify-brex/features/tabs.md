# Tabs

The bar at the top of the window shows the session's tabs. The user opens, switches and closes them
with keys or the mouse, and a new tab starts in the directory of the current one.

## Sub-features

- `tab-new` opens a tab and shows it.
- `tab-cwd` starts the new tab in the current directory.
- `tab-switch` shows another tab.
- `tab-close` closes the shown tab.
- `tab-start` opens the window on a named tab.
- `tab-move` drags a tab to another place, which Rex keeps.
- `tab-exit` moves to another tab when a tab's program ends.

## How to get to it (user POV)

- Press ctrl+shift+t, or click `+`, for a new tab.
- Click a tab, or use the keys the user bound for next, previous and numbered tabs.
- Use the key the user bound to close a tab, or end its program.
- Drag a tab along the bar. Escape, or letting go where it started, puts it back.
- Run `brex -s NAME -w TAB`, with the tab's number or label.

## Driving it with drive

Preconditions:

- The baseline, then `$d open -s alpha`. The title says `tab 1/1`.

- **New by key.** Run `$d key -M ctrl -M shift -k t -m shift -m ctrl`, then `$d title`. It says `tab 2/2`.
- **New by mouse, same directory.** Run `$d key "mkdir -p sub; cd sub" -k Return`, `$d click 984 12`, `$d key pwd -k Return`, `$d capture alpha`. The path ends in `/sub`, and the title says `tab 3/3`.
- **Click a tab.** Run `$d click 100 12`, then `$d title` and `$d shot tabs`. It says `tab 1/3`, and the first of three tabs is highlighted.
- **Drag a tab.** With three tabs and the first shown, note `$d rex api call -s alpha session.view | jq -c '[.windows[].window_id]'`. Run `$d pointer move 200 12`, `$d pointer down`, `$d pointer move 600 200`, `$d shot mid`, `$d pointer move 900 12`, `$d pointer up`. In `mid` the first tab is on top of the others, under the pointer's x. After the release the same command lists the first ID last, and `$d title` says `tab 3/3`. `$d capture alpha` shows nothing new. Tabs are labelled by place, so compare IDs rather than labels.
- **Next and previous.** Run `$d key -M ctrl -k space -m ctrl .`, then `$d title`: `tab 2/3`. Run `$d key -M ctrl -k space -m ctrl ,`, then `$d title`: `tab 1/3`.
- **Go to a number.** Run `$d key -M ctrl -M alt -k 2 -m alt -m ctrl`, then `$d title`: `tab 2/3`.
- **Close.** Run `$d key -M ctrl -k space -m ctrl x`, then `$d title` and `$d view alpha`. Both show two tabs.
- **Program ends.** Run `$d key exit -k Return`, then `$d title`: `tab 1/1`.
- **Start on a tab.** Press ctrl+shift+t once more, then run `$d close` and `$d open -s alpha -w 1`. The title says `tab 1/2`.
- **Unknown tab.** Run `$d close`, then `$d open -s alpha -w 9`. It exits 1 and lists the tabs there are.

## Gotchas

- A drag starts after 5 points sideways, and the tab moves a place once its leading edge passes a neighbour's middle: half a tab's width, then a whole width for each further place.
- With one tab the bar still shows, and the tab fills it. Tabs share the width evenly, so x depends on
  how many there are: with three, the first ends near x 322.
- Ending the last tab's program (or closing it) destroys the session in Rex when no detached block remains, and the window moves to another session instead of the picker. It opens the latest session shown earlier in this window that Rex still has, else the session after the ended one in Rex's order wrapping around, else a new session named by Rex. A session that ended leaves the window's visit order even if Rex still has a detached block. The picker returns only when brex created that session within two seconds, the picker was already open, or creating a session was refused.
- Keys, text, and paste typed as brex opens the next session by itself are thrown away until the new session is on screen plus 300 ms. A key held through the change does not repeat into the new session, and releasing it leaves no modifier stuck. Resize, focus, closing the window, and the pointer still work during that time. User switches and the picker are unchanged.
- Focus is shared by every client of the session. Another client, `$d rex` included, can move it.
