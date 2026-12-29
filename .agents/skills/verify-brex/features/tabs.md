# Tabs

The bar at the top of the window shows the session's icon and name, then its tabs, then `+` at the
right end. The user opens, switches and closes them with keys or the mouse, and a new tab starts in
the directory of the current one.

## Sub-features

- `tab-new` opens a tab and shows it.
- `tab-cwd` starts the new tab in the current directory.
- `tab-switch` shows another tab.
- `tab-close` closes the shown tab.
- `tab-start` opens the window on a named tab.
- `tab-move` drags a tab to another place, which Rex keeps.
- `tab-exit` moves to another tab when a tab's program ends.
- `tab-name` calls each tab after what runs in it, and keeps the name up to date.
- `tab-icon` shows a colored square with an icon for the program in each tab.
- `tab-look` draws the bar in both densities: compact tabs fill 26 points, comfortable ones are 24
  points tall inside a frame in a 32 point bar.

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
the tab. `icons.blood` has the table of names. Each kind has one of the theme's 16 colors:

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
- **Click a tab.** Run `$d click 100 12`, then `$d title` and `$d shot tabs`. It says `tab 1/3`, and the first of three tabs has a border in the accent color.
- **Drag a tab.** With three tabs and the first shown, note `$d rex api call -s alpha session.view | jq -c '[.windows[].window_id]'`. Run `$d pointer move 200 12`, `$d pointer down`, `$d pointer move 600 200`, `$d shot mid`, `$d pointer move 700 12`, `$d pointer up`. In `mid` the first tab is on top of the others, under the pointer's x, with the accent border. After the release the same command lists the first ID last, and `$d title` says `tab 3/3`. `$d capture alpha` shows nothing new. Tabs can share a name, so compare IDs.
- **Next and previous.** Run `$d key -M ctrl -k space -m ctrl .`, then `$d title`: `tab 2/3`. Run `$d key -M ctrl -k space -m ctrl ,`, then `$d title`: `tab 1/3`.
- **Go to a number.** Run `$d key -M ctrl -M alt -k 2 -m alt -m ctrl`, then `$d title`: `tab 2/3`.
- **Close.** Run `$d key -M ctrl -k space -m ctrl x`, then `$d title` and `$d view alpha`. Both show two tabs.
- **Program ends.** Run `$d key exit -k Return`, then `$d title`: `tab 1/1`.
- **Start on a tab.** Press ctrl+shift+t once more, then run `$d close` and `$d open -s alpha -w 1`. The title says `tab 1/2`.
- **Icons.** Run `$d key "exec -a claude sleep 60" -k Return` in one tab and `$d key "exec -a nvim sleep 60" -k Return` in another, then `$d shot icons`. The first has a red square with `*`, the second a blue one with `< >`, and a shell's is magenta with `>_`.
- **Themes.** Copy a `colors.toml` from `/usr/share/omarchy/themes/NAME/` to `/tmp/brex-verify-$UID/$RUN/home/.local/state/omarchy/current/theme/`, then `$d close` and `$d open -s alpha`. With no file, brex uses its own dark colors.
- **Unknown tab.** Run `$d close`, then `$d open -s alpha -w 9`. It exits 1 and lists the tabs there are.
- **Names.** In a new session, `$d title` starts with `zsh` and the folder. `$d key "vi notes" -k Return` makes it start with `vi`. For a title that goes away with its program, run `$d key "sh -c 'printf \"\033]0;fix the login\007\"; sleep 4'" -k Return`: the title starts with `fix the login`, and after four seconds with `zsh` again.
- **Name of a background tab.** With two tabs, take the first block's ID from `$d view alpha`, show the second tab, and type into the first from Rex: `$d rex send -b BLOCK "sh -c 'printf \"\033]0;building\007\"; sleep 60'"`, then `$d rex send-key -b BLOCK enter`. `$d shot names` shows `building` on the first tab.
- **Renamed by another client.** Run `$d rex api call session.set_window_label '{"session_id":"SESSION","window_id":"WINDOW","label":"notes"}'`, then `$d shot renamed`. The tab says `notes`.

## Gotchas

- A drag starts after 5 points sideways, and the tab moves a place once its leading edge passes a neighbour's middle: half a tab's width, then a whole width for each further place.
- Tabs have one width for all, at most 220 points, and start from the left beside the session's
  name. In session `alpha` in compact density the first starts near x 84, and with three tabs they
  end near x 304, 524 and 744. Past the last tab the bar does nothing when clicked.
- With many tabs they shrink to 110 points (119 in comfortable), then scroll. At that width some
  seven characters of the name show beside the icon, such as `notes r…`. At 1200 points wide, about
  ten tabs show at once.
- Tab names are drawn in the UI font. Accents, symbols and Chinese draw; emoji show as empty boxes,
  in the terminal too.
- Ending the last tab's program (or closing it) destroys the session in Rex when no detached block remains, and the window moves to another session instead of the picker. It opens the latest session shown earlier in this window that Rex still has, else the session after the ended one in Rex's order wrapping around, else a new session named by Rex. A session that ended leaves the window's visit order even if Rex still has a detached block. The picker returns only when brex created that session within two seconds, the picker was already open, or creating a session was refused.
- Keys, text, and paste typed as brex opens the next session by itself are thrown away until the new session is on screen plus 300 ms. A key held through the change does not repeat into the new session, and releasing it leaves no modifier stuck. Resize, focus, closing the window, and the pointer still work during that time. User switches and the picker are unchanged.
- Focus is shared by every client of the session. Another client, `$d rex` included, can move it.
