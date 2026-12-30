# Paths

brex can label every path on screen that exists on disk, so you can choose one without the mouse.
The action is `client.paths.pick` ("Pick a Path") and has no key until you bind it:

```lua
rex.bind("ctrl+space>f", "client.paths.pick")
```

brex finds absolute, `~/` and relative paths, with spaces or split over two lines, and takes the
`:12` after a file as its line. A relative path starts from the folder of the split it appears in.

![Letters over the start of each path in two terminals](assets/paths.png)

Type a label to highlight its path and open a menu beside it. Press a key, or click its row:

| Key | What it does |
| --- | --- |
| `e` | edits the path in nvim, in a new tab, at its line; quitting nvim closes the tab |
| `o` | opens it in its default app, with `xdg-open` |
| `s` | opens a shell in a new tab, in the folder or in the file's folder |
| `y` | copies the absolute path |
| `i` | inserts the absolute path into the focused split |
| `Shift+I` | inserts it relative to the folder the focused split's program is in |

Enter edits a file and opens a shell in a folder, and the menu writes `Enter` on that row.

Copying and inserting leave out the line number. Inserting works like a paste and never presses
Enter, and quotes the path only when a shell needs it. Your splits stay as they are, whatever you
choose. When brex can't do it, for example because the file has been deleted or no app opens it, a
message says why.

Escape, a click outside the menu or the shortcut again cancels.
