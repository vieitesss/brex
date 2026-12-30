# Tabs

The bar at the top of the window shows the session's icon and name, then its tabs, then `+` at the
right end. The user opens, switches and closes them with keys or the mouse, and a new tab starts in
the directory of the current one.

## Sub-features

- `tab-new` opens a tab and shows it.
- `tab-cwd` starts the new tab in the current directory.
- `tab-switch` shows another tab.
- `tab-close` closes the shown tab.
- `tab-cross` closes any tab with a click on the cross it shows under the pointer.
- `tab-start` opens the window on a named tab.
- `tab-move` drags a tab to another place, which Rex keeps.
- `tab-exit` moves to another tab when a tab's program ends.
- `tab-name` calls each tab after what runs in it, and keeps the name up to date.
- `tab-icon` shows a colored square with an icon for the program in each tab.
- `tab-status` marks a tab with what its programs report: working, waiting for you, done or failed.
- `tab-look` draws the bar in both densities: compact tabs fill 26 points, comfortable ones are 24
  points tall inside a frame in a 32 point bar.
- `tab-popup` lists a tab's blocks below it while the pointer rests on it.

## How names work

A tab is named by the first of these that there is:

1. The label a user gave it. Rex's automatic `Window 1234abcd` is not one.
2. The title set by the program in its focused block. A title whose program has ended is dropped.
3. The running program and its folder, such as `nvim ~/code/app`, with home as `~` and the folder
   dimmed. A folder that doesn't fit is cut from its start, before the program is.
4. The tab's number.

The app window's title starts with the active tab's name. Tabs that aren't shown are named from
Rex's events. brex asks Rex about a terminal once, after the bar is on screen, and takes news at
most ten times a second.

## How icons work

The icon is of the program running in the tab's focused block, also when a label or a title names
the tab. `src/look/icons.blood` has the table of names. Each kind has one of the theme's 16 colors:

| Kind | Icon | Color slot |
|---|---|---|
| agent (claude, pi, codex, ...) | `*` | 1, red |
| editor (nvim, hx, ...) | `< >` | 4, blue |
| server or build tool (node, python, ...) | globe | 2, green |
| git (git, lazygit, gh) | branch | 3, yellow |
| remote (ssh, mosh) | `@` | 6, cyan |
| shell | `>_` | 5, magenta |
| anything else | the program's first letter | 8, gray |

A tab whose program isn't known yet has an empty gray square.

## How status marks work

A program reports its status with OSC 7501, and Rex keeps the reports. brex marks the tab at its
right end:

| Report | Mark | Color |
|---|---|---|
| working | three dots in a row that pulse one after another; with progress, a ring filled that far | the accent (a strong gray without one) |
| blocked | a warning triangle | slot 3, yellow |
| done | a check in a circle | slot 2, green |
| error | a cross in a circle | slot 1, red |

`idle`, and a state brex doesn't know, show nothing. A tab with several reports or blocks shows
the one that needs you most: blocked, error, working, done. `done` and `error` go once the tab is
the active one in a focused window, and show again on a newer report. While a tab is blocked and
its program gives a message, the message shows in place of the name, unless the user named the tab.

While a tab is marked blocked or error and isn't the active one, its program's icon hops: up 3
points and down, then 1.5, in 0.7 s, again every 4 s from when the mark appeared. `animations =
false` stops it, and the popup and the headers never hop. A screenshot takes too long to time by
hand, so take a burst and keep the frames where the icon is up: `$d shot hop1; $d shot hop2; ...`.

Rex drops `working` and `blocked` reports when their program leaves the foreground, and keeps
`done` and `error`. A Rex without `program_status` gives no marks.

## How the popup works

Resting the pointer on a tab for 400 ms opens a list below it, on the tab's left edge or as far
left as it takes to stay in the window. It has a row for each block: tiled ones in the layout's
order, then floating and minimized ones, marked so. A row has the block's icon, its title or else
its program, its folder, and at the right the status word, the time since it changed or else the
progress, and the mark. The focused block's row is lighter and its title bold. It moves to another
tab at once, and closes when the pointer leaves the tabs, on a press, key or scroll, while a tab is
dragged and under the menu, the question and the picker. After a press, key or scroll it stays
closed until the pointer goes to another tab. It takes no key or pointer event. It fades in unless
animations are off.

## How to get to it (user POV)

- Press ctrl+shift+t, or click `+`, for a new tab.
- Click a tab, or use the keys the user bound for next, previous and numbered tabs.
- Use the key the user bound to close a tab, or end its program.
- Point at a tab and click the cross at its right end, before the room for the status mark.
- Drag a tab along the bar. Escape, or letting go where it started, puts it back.
- Run `brex -s NAME -w TAB`, with the tab's number or label.

## Driving it with drive

Preconditions:

- The baseline, then `$d open -s alpha`. The title says `tab 1/1`.

- **New by key.** Run `$d key -M ctrl -M shift -k t -m shift -m ctrl`, then `$d title`. It says `tab 2/2`.
- **New by mouse, same directory.** Run `$d key "mkdir -p sub; cd sub" -k Return`, `$d click 984 12`, `$d key pwd -k Return`, `$d capture alpha`. The path ends in `/sub`, and the title says `tab 3/3`.
- **Click a tab.** Run `$d click 100 12`, then `$d title` and `$d shot tabs`. It says `tab 1/3`, and the first of three tabs has a border in the accent color.
- **Drag a tab.** With three tabs and the first shown, note `$d rex api call -s alpha session.view | jq -c '[.windows[].window_id]'`. Run `$d pointer move 200 12`, `$d pointer down`, `$d pointer move 600 200`, `$d shot mid`, `$d pointer move 700 12`, `$d pointer up`. In `mid` the first tab is on top of the others, under the pointer's x, with the accent border. After the release the same command lists the first ID last, and `$d title` says `tab 3/3`. `$d capture alpha` shows nothing new. Tabs can share a name, so compare IDs.
- **Next and previous.** Run `$d key -M ctrl -k space -m ctrl .`, then `$d title`: `tab 2/3`. Run `$d key -M ctrl -k space -m ctrl ,`, then `$d title`: `tab 1/3`.
- **Go to a number.** Run `$d key -M ctrl -M alt -k 2 -m alt -m ctrl`, then `$d title`: `tab 2/3`.
- **Close.** Run `$d key -M ctrl -k space -m ctrl x`, then `$d title` and `$d view alpha`. Both show two tabs.
- **Close by the cross.** With three tabs and the first shown, `$d pointer move 400 12; $d shot cross` shows a cross on the second tab only, and `$d pointer move 491 12` tints it. `$d click 491 12`, then `$d title`: `tab 1/2`. The cross is hidden while a tab is dragged, and letting go off it closes nothing.
- **Program ends.** Run `$d key exit -k Return`, then `$d title`: `tab 1/1`.
- **Start on a tab.** Press ctrl+shift+t once more, then run `$d close` and `$d open -s alpha -w 1`. The title says `tab 1/2`.
- **Icons.** Run `$d key "exec -a claude sleep 60" -k Return` in one tab and `$d key "exec -a nvim sleep 60" -k Return` in another, then `$d shot icons`. The first has a red square with `*`, the second a blue one with `< >`, and a shell's is magenta with `>_`.
- **Status.** A report is an escape the shell can print: `$d key "printf '\\033]7501;state=blocked:msg=aGVsbG8=\\a'" -k Return`. Fields are separated by `:`, `msg` is base64, and `id=NAME` gives a record of its own. `done` and `error` go at once on the tab you're typing in, so report them into a background tab with `$d rex send` as under *Name of a background tab*, or from the shown one after a delay: `sleep 2; printf ...`, then switch away. `$d rex api call com.superlogical.terminal.program_status '{"session_id":"SESSION","block_id":"BLOCK"}'` shows what Rex holds. `state=working` pulses, `state=working:progress=40` fills two fifths, and `printf '\033c'` clears every record.
- **Themes.** Copy a `colors.toml` from `/usr/share/omarchy/themes/NAME/` to `/tmp/brex-verify-$UID/$RUN/home/.local/state/omarchy/current/theme/`, then `$d close` and `$d open -s alpha`. With no file, brex uses its own dark colors.
- **Popup.** `$d pointer move 150 12; sleep 1; $d shot popup`. The first tab's blocks are listed under it. `$d pointer move 400 12; $d shot popup2` lists the second tab's, and `$d pointer move 400 300` closes it.
- **Popup rows.** Give a tab a split, a floating block (blocks.md) and a minimized one: `$d rex api call -s alpha session.set_layer_state '{"window_id":"WINDOW","layer_id":"LAYER","state":"minimized"}'`, with both IDs from `session.view`. A new tab for an agent: `$d rex run -s alpha -- bash -c "printf '\\033]7501;state=working\\a'; exec -a claude sleep 900"`.
- **Unknown tab.** Run `$d close`, then `$d open -s alpha -w 9`. It exits 1 and lists the tabs there are.
- **Names.** In a new session, `$d title` starts with `zsh` and the folder. `$d key "vi notes" -k Return` makes it start with `vi`. For a title that goes away with its program, run `$d key "sh -c 'printf \"\033]0;fix the login\007\"; sleep 4'" -k Return`: the title starts with `fix the login`, and after four seconds with `zsh` again.
- **Name of a background tab.** With two tabs, take the first block's ID from `$d view alpha`, show the second tab, and type into the first from Rex: `$d rex send -b BLOCK "sh -c 'printf \"\033]0;building\007\"; sleep 60'"`, then `$d rex send-key -b BLOCK enter`. `$d shot names` shows `building` on the first tab.
- **Renamed by another client.** Run `$d rex api call session.set_window_label '{"session_id":"SESSION","window_id":"WINDOW","label":"notes"}'`, then `$d shot renamed`. The tab says `notes`.

## Gotchas

- The hidden sway has a keyboard only while `wtype` runs, so brex otherwise has no focus (its
  cursor is hollow) and a visit to a tab clears no `done` or `error` mark. Hold one while you
  click: `$d key -s 15000 -k Shift_L &`.
- ctrl+alt+1 and ctrl+alt+2 are the only number keys the private config binds. Click the others.
- Reports from a command that then ends: `working` and `blocked` go with it. Report from the shell
  itself with `printf`, or keep the command running with `sleep`.
- A drag starts after 5 points sideways, and the tab moves a place once its leading edge passes a neighbour's middle: half a tab's width, then a whole width for each further place.
- Tabs have one width for all, at most 220 points, and start from the left beside the session's
  name. In session `alpha` in compact density the first starts near x 84, and with three tabs they
  end near x 304, 524 and 744. Past the last tab the bar does nothing when clicked.
- With many tabs they shrink to 110 points (119 in comfortable), then scroll. At that width some
  seven characters of the name show beside the icon, such as `notes r…`. At 1200 points wide, about
  ten tabs show at once.
- Tab names are drawn in the UI font. Accents, symbols and Chinese draw; emoji show as empty boxes,
  in the terminal too.
- With the default `last_tab` (closing.md has the other), ending the last tab's program (or closing it) destroys the session in Rex when no detached block remains, and the window moves to another session instead of the picker. It opens the latest session shown earlier in this window that Rex still has, else the session after the ended one in Rex's order wrapping around, else a new session named by Rex. A session that ended leaves the window's visit order even if Rex still has a detached block. The picker returns only when brex created that session within two seconds, the picker was already open, or creating a session was refused.
- Keys, text, and paste typed as brex opens the next session by itself are thrown away until the new session is on screen plus 300 ms. A key held through the change does not repeat into the new session, and releasing it leaves no modifier stuck. Resize, focus, closing the window, and the pointer still work during that time. User switches and the picker are unchanged.
- Focus is shared by every client of the session. Another client, `$d rex` included, can move it.
