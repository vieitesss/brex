# Blocks

A tab can hold several blocks. The user splits the current one, moves between them, zooms one and
closes it. brex draws the tiled blocks in their split layout, outlines the focused one and says
which one it is in the title.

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

- **Split right, side by side.** Run `$d key -M ctrl -k space -m ctrl v`, then `$d title` and `$d shot split`. The title says `block 2/2`, and the shot shows two terminals side by side with the focused one outlined.
- **Split down.** Run `$d key -M ctrl -k space -m ctrl -- -`, then `$d title` and `$d view alpha`. The title says `block 3/3`, and Rex shows one tab with 3 blocks.
- **Move left.** Run `$d key -M ctrl -k space -m ctrl h`, then `$d title`. It says `block 1/3`.
- **Keys follow the focus.** Run `$d key "echo in-first" -k Return`, then `$d capture alpha` and `$d shot focus`. Both show `in-first`.
- **Click to focus.** Run `$d click 750 200`, then `$d title` and `$d view alpha`. The title says `block 2/3`, and Rex's `focused` changes to that block.
- **Zoom.** Run `$d key -M ctrl -k space -m ctrl m`, then `$d view alpha` and `$d shot zoom`. `zoomed` equals `focused`, and the shot shows that block filling the window. Repeat the key: `zoomed` is `null` and the other blocks are back.
- **Close one.** Run `$d key -M ctrl -M shift -k w -m shift -m ctrl`, then `$d title` and `$d shot close`. The title says `/2`, and the shot shows the remaining two blocks.

## Gotchas

- Split blocks are drawn in their own rectangles. A floating block is drawn in its layer's bounds
  over the tiled blocks (the whole window when the layer has no bounds), and a zoomed block fills
  the window while `$d view` still shows Rex's other blocks.
- `--` is needed before `-`, or `wtype` reads it as an option.
- Closing the only block of a tab closes the tab.
