# Settings

`ctrl+,` opens the settings panel over the session. Press it again or Escape, or click outside the
panel, to close it. To open it with other keys, bind the action `client.settings.open` in your Rex
config:

```lua
rex.bind("ctrl+space>o", "client.settings.open")
```

![The settings panel over a session, on its Interface page](assets/settings.png)

The panel has a sidebar of four pages (tabs across the top in a narrow window):

- **Interface** — Panes (Pane style, Highlight active pane edges, Dim inactive panes, Pane headers),
  Closing (Confirm before closing, Closing last tab) and Animation (Animations).
- **Themes** — Colors (Omarchy theme or brex's own).
- **Terminal** — Typography (a live preview in the chosen font and size, Terminal font, Font size)
  and Titles (Tab names).
- **Shortcuts** — Main keys, followed by a read-only list of brex's default built-in shortcuts
  derived from the bindings brex sends to Rex. Your Rex config can change them.

It opens on Interface, on the first row. `Tab` and `Shift+Tab` move between the sidebar and the
rows. In the sidebar, up and down change the page and Enter enters its rows. In the rows, up and
down move, left and right change a value (`‹ value ›` for sizes and lists, with the arrow hidden at
a limit; switches for on/off), and Enter goes to the next value or opens the list of installed
monospace fonts on Terminal font. In the font list, type to narrow it, Enter or a click chooses a
font, and Escape goes back without choosing. A click works on every page and control. A page that
doesn't fit scrolls to keep the chosen row in view. Each change shows at once and is saved to the
settings file, whose path is shown at the bottom.

brex reads `$XDG_CONFIG_HOME/brex/settings.toml`, or `~/.config/brex/settings.toml`. It works
without the file and doesn't create it. Write one `key = value` a line, with `#` comments. A change
shows in every open brex window within about a second.

| Key | Values | Default |
|---|---|---|
| `font` | a font family name; `""` is the system's monospace | `""` |
| `font_size` | 6 to 72, the terminal text size in points | `13` |
| `colors` | `"omarchy"`, the current Omarchy theme, or `"brex"`, always the built-in palette | `"omarchy"` |
| `tab_names` | `"titles"`, the title a program sets, or `"programs"`, always the program and folder | `"titles"` |
| `look` | `"compact"` or `"comfortable"` | `"compact"` |
| `highlight_split` | `true` draws an accent border on the focused split | `true` |
| `dim_splits` | `true` dims the other splits | `true` |
| `split_headers` | `true` shows headers beside other splits, and on hover | `true` |
| `animations` | `true` glides splits to their places as they open, close or zoom, slides tabs to theirs when their order or number changes or the bar scrolls to the active one, fades the highlight to the focused one, bounces the icon of a tab whose program waits for you or failed, scrolls a pane smoothly with the wheel or, on Wayland, a touchpad, where a flick keeps it moving, and glides a pane's cursor to its new cell; with `false` the cursor jumps there | `true` |
| `confirm_close` | `"never"`, `"automatic"` or `"always"`: whether brex asks before it closes a split or a tab | `"automatic"` |
| `last_tab` | `"close_session"` removes a session that runs out of tabs, `"keep_session"` gives it a new one | `"close_session"` |
| `shortcut_keys` | `"ctrl+shift"`, `"alt"`, `"alt+shift"`, `"ctrl+alt"`, `"super"` or `"super+shift"`: the modifier for brex's main tab, split, session and zoom shortcuts | `"ctrl+shift"` |
| `icons` | a folder of your own PNG icons for programs; a `~` at its start is your home; only the file sets it | `""` |

`"automatic"` asks when a program other than the shell runs in what would close. The question names
the programs that would end, and the tab when a whole tab would close. A shell
running a script or a `-c` command counts as one too: brex reads that from `/proc`, so it only
tells on Linux, with the Rex server on the same machine. A terminal whose program brex doesn't
know yet counts as running one. The question takes Enter for the
chosen button, at first Close, and Escape to cancel; the arrows and Tab move between the buttons,
and a click outside the panel cancels. brex doesn't ask when a program ends by itself or when
another client closes something.

With `"close_session"`, brex removes a session when its last tab closes and opens the one you were
in before, or a new one. With `"keep_session"`, the session you are looking at gets a new tab in
the folder of the tab that closed, or your home, whoever closed it. A new tab that lives under 2
seconds ends the session as `"close_session"` does, so a broken shell can't open tabs forever.

With `icons`, a tab or split header shows `<name>.png` from that folder in place of brex's drawn
icon. Make each file square, with a transparent background, at most 2048 pixels a side and 4 MiB.
The name is the program's without a version number at its end, so `python3.12` is `python.png`.
These programs use another name:

| Program | File |
|---|---|
| `claude` | `claude-code.png` |
| `nvim` | `neovim.png` |
| `hx` | `helix.png` |
| `agy` | `antigravity.png` |
| `git`, `lazygit` | `git.png` |
| `gh` | `github.png` |
| `npm`, `npx`, `node` | `node.png` |
| any shell | `shell.png` |

A program without a usable file keeps its drawn icon. brex reads each file once: to load a file you
changed, restart brex.

A tab name you give by hand is used whatever `tab_names` says. A desktop may keep Super keys for
itself, as Omarchy does with Super+W. brex ignores a key it doesn't know.
A bad value counts as that key's default, and brex names the line on stderr.
