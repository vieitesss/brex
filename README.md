# brex

brex is a native Linux client for [Rex](https://www.superlogical.com/rex/docs), a terminal
multiplexer. It shows a Rex session in its own window with tabs, splits, floating blocks, and a
session picker.

## Requirements

- Linux on x86_64, with Wayland or X11
- A Vulkan driver
- Rex, with its server running on this machine
- glibc 2.38 or newer, and the Wayland, XCB, xkbcommon, FreeType, HarfBuzz and Fontconfig libraries,
  which desktop distributions usually have
- `fc-match` for bold and italic text (the `fontconfig` package on Debian and Ubuntu, separate from
  `libfontconfig1`)
- `curl` for the installer
- For [the path menu](#paths), `nvim` to edit a file and `xdg-open` to open it (the `xdg-utils`
  package on Debian and Ubuntu)

## Install

Install the latest release:

```sh
curl -fsSL https://github.com/vieitesss/brex/releases/latest/download/install.sh | sh
```

The installer verifies the checksum and installs brex to `~/.local`, with an entry for your app
launcher. To read the script before running it, run the `curl` command without `| sh`.

To install to another directory or choose a specific release, set `BREX_PREFIX` or `BREX_VERSION`
on `sh`:

```sh
curl -fsSL https://github.com/vieitesss/brex/releases/latest/download/install.sh | BREX_PREFIX=/opt/brex BREX_VERSION=v0.3.0 sh
```

## Use

Open **brex** from your app launcher, or run it:

| Command | Opens |
|---|---|
| `brex` | the last session you had open, or a list to pick one from |
| `brex -s work` | the session `work` |
| `brex -s work -w notes` | its window `notes`, which brex shows as a tab |

The tab under the pointer has a cross at its right end. Click it to close that tab, whether or not
it is the one shown.

Your Rex shortcuts work in brex too. It adds these, which your Rex config can change:

| Keys | Do |
|---|---|
| `ctrl+shift+s` | open, create or switch session |
| `ctrl+shift+t` | new tab |
| `ctrl+shift+w` | close the terminal |
| `ctrl+=` or `ctrl++` | increase the terminal text size |
| `ctrl+-` | decrease the terminal text size |
| `ctrl+0` | reset the terminal text size to the one in your settings |
| `ctrl+,` | open or close the settings |

brex connects to `$REX_SERVER` when it is set to a Unix socket, and to your own Rex server otherwise.

## Paths

brex can label every path on screen that exists on disk, so you can choose one without the mouse.
The action is `client.paths.pick` ("Pick a Path") and has no key until you bind it:

```lua
rex.bind("ctrl+space>f", "client.paths.pick")
```

brex finds absolute, `~/` and relative paths, with spaces or split over two lines, and takes the
`:12` after a file as its line. A relative path starts from the folder of the split it appears in.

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

## Settings

`ctrl+,` opens a menu with every setting over the session. Press it again or Escape, or click
outside the panel, to close it. To open it with other keys, bind the action `client.settings.open`
in your Rex config:

```lua
rex.bind("ctrl+space>o", "client.settings.open")
```

Up and down move between the rows, left and right change a value, and Enter or a click on a value
goes to the next one. Font opens a list of the installed monospace fonts: type to narrow it, and
press Escape to go back. Each change shows at once and is saved to the settings file, whose path is
the menu's last line.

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

A tab name you give by hand is used whatever `tab_names` says. brex ignores a key it doesn't know.
A bad value counts as that key's default, and brex names the line on stderr.

## Develop

You need [mise](https://mise.jdx.dev), Clang 19 or newer, and the development packages of the
libraries above. `sudo tools/get-wgpu` installs the version of wgpu-native that brex draws with.

```sh
mise exec -- blood pkg fetch          # once, after cloning
git config core.hooksPath .githooks   # once, after cloning
mise run check                        # typecheck, lint and test
mise run install                      # build this checkout and install it in ~/.local
```

The commit hook checks the working tree, not only what is staged.

brex uses a [fork of Blood](https://github.com/vieitesss/blood) (branch `brex-motion-touchpad`) for
Linux text fixes: missing characters come from other installed fonts, fixed-width ones first for
terminal text, right-to-left words keep their order, text draws at every size with bitmap fonts,
emoji draw in color from a font such as Noto Color Emoji, and a font after the first in its collection
file (`.ttc`) can be chosen. It also draws a pane's text and cursor between cells, and tells a Wayland
touchpad from a wheel, for the smooth scrolling and the gliding cursor. To
move to a new Blood release, copy its commits onto the new tag in a new branch, push it, set the release
in `mise.toml` and the pinned commit in `package.blood`, then run `blood pkg lock`. Keep the old branch:
earlier brex commits pin it. brex returns to the official packages once Blood has these changes.

`tools/blood-release` says whether the newest Blood release has them: it draws text with that release's own
code. It needs Terminess Nerd Font Mono, a Chinese font, an Arabic font and a fixed-width font with `✻`
and `⎿`, such as Adwaita Mono, a color emoji font such as Noto Color Emoji, and a font collection such as
Noto CJK. When it reports every fix, set the release in `mise.toml`, make the
dependencies in `package.blood` `.Blood` again, run `blood pkg lock` and `mise run check`, then delete
the tool and these two paragraphs.

To release, set the new version in `package.blood` and `rex.blood`, then push a tag such as `v0.2.0`.

## License

[MIT](LICENSE). Releases include wgpu-native, under MIT or Apache 2.0.
