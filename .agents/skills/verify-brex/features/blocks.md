# Blocks

A tab can hold several blocks. The user splits the current one, moves between them, zooms one and
closes it. brex shows only the block that has the focus and says which one it is in the title.

## Sub-features

- `block-split` adds a block and focuses it.
- `block-focus` moves to the neighbor in a direction.
- `block-zoom` turns zoom on and off in Rex.
- `block-close` closes the focused block.

## How to get to it (user POV)

- Press ctrl+shift+w to close the current block.
- Use the keys the user bound in their Rex config for splitting, moving and zooming.

## Driving it with drive

Preconditions:

- The baseline, then `$d open -s alpha`. The title says `block 1/1`.

- **Split right.** Run `$d key -M ctrl -k space -m ctrl v`, then `$d title`. It says `block 2/2`.
- **Split down.** Run `$d key -M ctrl -k space -m ctrl -- -`, then `$d title` and `$d view alpha`. The title says `block 3/3`, and Rex shows one tab with 3 blocks.
- **Move left.** Run `$d key -M ctrl -k space -m ctrl h`, then `$d title`. It says `block 1/3`.
- **Keys follow the focus.** Run `$d key "echo in-first" -k Return`, then `$d capture alpha` and `$d shot focus`. Both show `in-first`.
- **Zoom.** Run `$d key -M ctrl -k space -m ctrl m`, then `$d view alpha`. `zoomed` equals `focused`. Repeat the key, and `zoomed` is `null`.
- **Close.** Run `$d key -M ctrl -M shift -k w -m shift -m ctrl`, then `$d title`. It says `/2`.

## Gotchas

- A split doesn't divide the window: only the focused block is drawn. Check the title and `$d view`,
  not the picture, for how many there are.
- Zoom looks the same in the window for that reason. Only `$d view` shows it.
- `--` is needed before `-`, or `wtype` reads it as an option.
- Closing the only block of a tab closes the tab.
