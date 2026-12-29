# Blocks

A tab can hold several blocks. The user splits the current one, moves between them, zooms one and
closes it. brex draws the tiled blocks in their split layout, gives each a border with the focused one's in
the theme's accent, dims the text of the others and says which one is focused in the title.

## Sub-features

- `block-split` adds a block and focuses it.
- `block-focus` moves to the neighbor in a direction.
- `block-resize` moves the split border next to the focused block one step.
- `block-zoom` turns zoom on and off in Rex.
- `block-close` closes the focused block.

## How to get to it (user POV)

- Press ctrl+shift+w to close the current block.
- Use the keys the user bound in their Rex config for splitting, moving, resizing and
  zooming.

## Driving it with drive

Preconditions:

- The baseline, then `$d open -s alpha`. The title says `block 1/1`.

- **Split right, side by side.** Run `$d key -M ctrl -k space -m ctrl v`, then `$d title` and `$d shot split`. The title says `block 2/2`, and the shot shows two terminals side by side, the focused one with a whole accent border and the other dimmed.
- **Split down.** Run `$d key -M ctrl -k space -m ctrl -- -`, then `$d title` and `$d view alpha`. The title says `block 3/3`, and Rex shows one tab with 3 blocks.
- **Move left.** Run `$d key -M ctrl -k space -m ctrl h`, then `$d title`. It says `block 1/3`.
- **Keys follow the focus.** Run `$d key "echo in-first" -k Return`, then `$d capture alpha` and `$d shot focus`. Both show `in-first`.
- **Click to focus.** Run `$d click 750 200`, then `$d title` and `$d view alpha`. The title says `block 2/3`, and Rex's `focused` changes to that block.
- **Zoom.** Run `$d key -M ctrl -k space -m ctrl m`, then `$d view alpha` and `$d shot zoom`. `zoomed` equals `focused`, and the shot shows that block filling the window. Repeat the key: `zoomed` is `null` and the other blocks are back.
- **Close one.** Run `$d key -M ctrl -M shift -k w -m shift -m ctrl`, then `$d title` and `$d shot close`. The title says `/2`, and the shot shows the remaining two blocks.
- **Split left and up.** On a fresh window: `$d close`; `$d open -s beta`; run `$d key -M ctrl -k space -m ctrl s`. `$d title` says `block 1/2` and the new block is on the left. Then `$d close`; `$d open -s gamma`; run `$d key -M ctrl -k space -m ctrl u`; `$d title` says `block 1/2` with the new block above. `$d view` and `$d shot` show two blocks.
- **Resize.** Make a horizontal split with `$d key -M ctrl -k space -m ctrl v`, then run the resize binding `$d key -M ctrl -k space -m ctrl -M shift -k l -m shift` (right). Each press moves the nearest border on that axis by 5% of the ratio: `shift+l` and `shift+j` add 0.05, `shift+h` and `shift+k` subtract 0.05. The ratio stays in [0.05, 0.95]: a press at a limit sends nothing, and a ratio another client set outside them moves one step toward the middle, never against the key. Read it with `$d rex api call -s alpha session.view | jq '.windows[0].layers[] | {kind, ratio: .layout.split.ratio}'` and check the shot. With the focused block in a floating layer, the press moves that layer's own border inside its bounds; the tiled border stays put.
- **Floating block.** Run `$d rex api call -s alpha session.new_layer '{"bounds":[0.2,0.2,0.6,0.6],"focus":true,"layout":{"block":{"flavor":"com.superlogical.terminal.shell"}}}'`. `bounds` is `[x, y, width, height]` as shares of the window. The new block is focused and drawn over the tiled blocks: `$d title` counts it, `$d view alpha` shows the floating layer, and `$d shot` shows it over the window. Split it with the split keys (`ctrl+space` then `v` right, `s` left, `-` down or `u` up), then resize its border with the resize keys as above. `$d click 100 200` focuses the tiled block outside it again.

## Gotchas

- With one block, and for a zoomed one, there is no border or padding. Otherwise, in the Compact
  density (the default) neighbours share one 1-point line and the blocks reach the window's edges;
  in Comfortable (`DEFAULT` in `look.blood`, a rebuild) there are 4 points between and around them.
  A press on a border or gap reaches no block.
- The accent is Omarchy's theme's: without a `colors.toml` under the private home
  (`/tmp/brex-verify-$UID/$RUN/home/.local/state/omarchy/current/theme/`, read when the window
  opens and again after `current/theme.generation` changes) the focused border is gray.
- Split blocks are drawn in their own rectangles. A floating block is drawn in its layer's bounds
  over the tiled blocks (the whole window when the layer has no bounds), and a zoomed block fills
  the window while `$d view` still shows Rex's other blocks.
- A resize on an axis with no border, or while the tab is zoomed, sends nothing.
- `--` is needed before `-`, or `wtype` reads it as an option.
- Closing the only block of a tab closes the tab.
