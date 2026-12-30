# Paths

A label over every path on screen that exists on disk. Typing a label highlights its path.

## Sub-features

- `paths-labels` labels the paths in every visible block, tiled and floating, scrollback included,
  each looked up from the folder of the block's program. A path under a floating block or a header
  gets none. Labels are one letter up to 26 paths, otherwise two.
- `paths-choose` highlights every cell of the chosen path. Keys stay back until it is cancelled.
- `paths-cancel` is Escape, the shortcut again or a click, and happens by itself when a block, the
  window or the text size changes.
- `paths-none` says "No paths on screen" for 2 seconds or until a key, which reaches the program.

## How to get to it (user POV)

- Bind `client.paths.pick` in Rex's config and press that key. `scripts/init.lua` uses
  ctrl+space, then f.

## Driving it with drive

Preconditions: the README's baseline, then `$d open -s alpha`.

    $d key "clear; ls -d /etc/hosts /etc/passwd" -k Return
    $d key -M ctrl -k space -m ctrl f    # ctrl+space, then f
    $d shot labels
    $d key s                             # choose a label
    $d shot chosen
    $d key -k Escape

- **Two rows.** Print a path split by the program, such as `printf '/etc/ho\nsts\n'`.
- **Floating block.** Make one with the `session.new_layer` call in `blocks.md`.
- **None.** `clear` first, then press the shortcut and take a shot at once.

## Gotchas

- Labels stand on the text as it was when pressed. Wait for the program's output before pressing.
- The message lasts 2 seconds, so take its shot right after the key.
