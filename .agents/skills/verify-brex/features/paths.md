# Paths

A label over every path on screen that exists on disk. Typing a label highlights its path and opens
a menu beside it.

## Sub-features

- `paths-labels` labels the paths in every visible block, tiled and floating, scrollback included,
  each looked up from the folder of the block's program. A path under a floating block or a header
  gets none. Labels are one letter up to 26 paths, otherwise two.
- `paths-menu` opens under the chosen path, above it when there is no room below, always inside the
  window. It shows the path with its `:line`, cut in the middle when wider than the window, and a
  row per action. Keys other than the actions stay back.
- `paths-copy` is `y`: the absolute path, without the line, goes to the clipboard.
- `paths-insert` is `i` (absolute) or `Shift+I` (relative to the folder the focused block's program
  is in now). It pastes into the focused block, quoted only when a shell needs it, without Enter.
  With no terminal focused, or a control character in the path, a message says so.
- `paths-cancel` is Escape, the shortcut again or a click outside the menu, and happens by itself
  when a block, the window or the text size changes.
- `paths-none` says "No paths on screen" for 2 seconds or until a key, which reaches the program.

## How to get to it (user POV)

- Bind `client.paths.pick` in Rex's config and press that key. `scripts/init.lua` uses
  ctrl+space, then f.

## Driving it with drive

Preconditions: the README's baseline, then `$d open -s alpha`.

    $d key "clear; ls -d /etc/hosts /etc/passwd" -k Return
    $d key -M ctrl -k space -m ctrl f    # ctrl+space, then f
    $d shot labels
    $d key s                             # choose a label: its menu opens
    $d shot menu
    $d key i                             # or y; a row can be clicked too
    # Shift+I instead of i: $d key -M shift -k I -m shift
    $d shot inserted

- **Copy.** After `y`, read the clipboard with `wl-paste` inside the hidden sway.
- **Above and at the right edge.** Print a path on the last row, or move the cursor to the right
  edge first, with `printf '\e[999C\e[10D/etc/hosts\n'`.
- **Two rows.** Print a path split by the program, such as `printf '/etc/ho\nsts\n'`.
- **Floating block.** Make one with the `session.new_layer` call in `blocks.md`.
- **None.** `clear` first, then press the shortcut and take a shot at once.

## Gotchas

- Labels stand on the text as it was when pressed. Wait for the program's output before pressing.
- A message lasts 2 seconds, so take its shot right after the key.
