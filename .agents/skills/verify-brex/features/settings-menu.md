# Settings menu

A panel over the dimmed session with every setting: the headings Terminal, Appearance, Splits and
Closing, each row a name and its value. The last line says where the settings file is.

## Sub-features

- `menu-open` opens and closes with ctrl+, (the action `client.settings.open`); Escape and a click
  outside the panel close it too. It takes the place of the session picker over a session and of
  the question before a close, and shows over the picker that is alone in the window.
- `menu-keys` moves with up and down, changes with left and right, and Enter goes to the next
  value. Font size goes by 1 from 6 to 72.
- `menu-click` goes to the next value on a click on a value; a click on a name only chooses the row.
- `menu-font` lists "System default" and the monospace families brex can load; typing narrows it,
  Enter or a click takes one, Escape goes back.
- `menu-save` shows each change at once and writes it to the file. A file that can't be written is
  said in the line above the path, and the value stays.
- `menu-follow` shows a change someone makes in the file while it is open.

## How to get to it (user POV)

- Press ctrl+, in an open window.
- Or bind `client.settings.open` in Rex's config and press that key.

## Driving it with drive

Preconditions: the README's baseline, then `$d open -s alpha`. The settings file is the run's own:

    f=/tmp/brex-verify-$UID/$RUN/home/.config/brex/settings.toml
    $d key -M ctrl -k comma -m ctrl     # ctrl+,
    $d shot menu
    $d key -k Down -k Right             # Font size, one bigger
    cat "$f"                            # font_size = 14

- **Rows.** `-k Down` and `-k Up` move; `-k Left`, `-k Right` and `-k Return` change. After each,
  read `$f` and look at a shot.
- **Clicks.** On the 1000x700 screen in Compact, values are around x 700. Take a shot first and
  click where the value is.
- **Font list.** `$d key -k Return` on the Font row, type a part of a name, `-k Return`.
- **Small window.** `swaymsg output HEADLESS-1 resolution 240x160` with the run's `SWAYSOCK`
  (see `scripts/drive`).
- **A file that can't be written.** `chmod a-w "$(dirname "$f")"`, then change a row;
  `chmod u+w` it afterwards.
- **Light.** Copy `/usr/share/omarchy/themes/catppuccin-latte/colors.toml` to
  `home/.local/state/omarchy/current/theme/` before `$d open`.

## Gotchas

- A file made read-only is still replaced, because brex writes a new file beside it and renames it
  over. Take the write permission from the directory to see a failed save.
- The font list comes from the run's fontconfig: use `$d up --user-fonts` to see the user's fonts.
