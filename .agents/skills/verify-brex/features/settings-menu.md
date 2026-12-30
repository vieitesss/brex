# Settings menu

A panel over the dimmed session with a sidebar of four pages (tabs across the top in a narrow
window): Interface, Themes, Terminal and Shortcuts. Rows sit inside bordered groups with the group
heading outside and hairlines between rows. The bottom bar shows the settings file path.

## Sub-features

- `menu-open` opens and closes with ctrl+, (the action `client.settings.open`); Escape and a click
  outside the panel close it too. It opens on Interface, on the first row. It takes the place of
  the session picker over a session and of the question before a close, and shows over the picker
  that is alone in the window.
- `menu-pages` moves between the sidebar and rows with Tab / Shift+Tab. In the sidebar, up and down
  switch page and Enter moves into its rows. In a narrow window the sidebar becomes a row of tabs
  on top.
- `menu-keys` moves with up and down, changes with left and right, and Enter goes to the next
  value. Switches toggle on/off; steppers show `‹ value ›` with arrows hidden at font size limits
  (6 to 72).
- `menu-click` switches pages, selects rows, and activates switches, steppers and the font button.
- `menu-font` opens from Terminal → Terminal font, listing "System default" and the monospace
  families brex can load; typing narrows it, Enter or a click takes one, Escape goes back.
- `menu-shortcuts` shows Main keys and a read-only list of brex's default bindings derived from
  what brex sends to Rex, updating live when Main keys changes.
- `menu-save` shows each change at once and writes it to the file (including Animations). A file
  that can't be written is said in the line above the path, and the value stays.
- `menu-follow` shows a change someone makes in the file while it is open.
- `menu-scroll` scrolls a page that doesn't fit, keeping the chosen row in view.

## How to get to it (user POV)

- Press ctrl+, in an open window.
- Or bind `client.settings.open` in Rex's config and press that key.

## Driving it with drive

Preconditions: the README's baseline, then `$d open -s alpha`. The settings file is the run's own:

    f=/tmp/brex-verify-$UID/$RUN/home/.config/brex/settings.toml
    $d key -M ctrl -k comma -m ctrl     # ctrl+,
    $d shot menu
    $d key -k Tab -k Down -k Down -k Return   # Terminal page
    $d key -k Down -k Right                   # Font size, one bigger
    cat "$f"                                  # font_size = 14

- **Sidebar & pages.** `-k Tab` moves between sidebar and rows; `-k Up` / `-k Down` change page;
  `-k Return` enters rows. Click any sidebar item (or top tab when narrow) to switch page.
- **Rows.** `-k Down` and `-k Up` move; `-k Left`, `-k Right` and `-k Return` change. After each,
  read `$f` and look at a shot.
- **Font list.** Navigate to Terminal → Terminal font, `$d key -k Return`, type a part of a name,
  `-k Return`.
- **Small / narrow window.** `swaymsg output HEADLESS-1 resolution 440x500` (tabs on top) or
  `240x160` (scrolling) with the run's `SWAYSOCK` (see `scripts/drive`).
- **A file that can't be written.** `chmod a-w "$(dirname "$f")"`, then change a row;
  `chmod u+w` it afterwards.
- **Light.** Copy `/usr/share/omarchy/themes/catppuccin-latte/colors.toml` to
  `home/.local/state/omarchy/current/theme/` before `$d open`.

## Gotchas

- A file made read-only is still replaced, because brex writes a new file beside it and renames it
  over. Take the write permission from the directory to see a failed save.
- The font list comes from the run's fontconfig: use `$d up --user-fonts` to see the user's fonts.
