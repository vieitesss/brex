<div align="center">

<img src="packaging/brex.svg" width="128" height="128" alt="brex icon: three red terminal splits that form an animal's head with one eye">

# brex

**A native Linux client for [Rex](https://www.superlogical.com/rex/docs), written in [Blood](https://blood-lang.org).**

[![Latest release](https://img.shields.io/github/v/release/vieitesss/brex?color=dc1f3a&labelColor=0e0e0e)](https://github.com/vieitesss/brex/releases/latest)
[![Checks](https://img.shields.io/github/actions/workflow/status/vieitesss/brex/check.yml?branch=main&label=checks&labelColor=0e0e0e)](https://github.com/vieitesss/brex/actions/workflows/check.yml)
[![Made in Blood](https://img.shields.io/badge/made_in-Blood-dc1f3a?labelColor=0e0e0e)](https://blood-lang.org)
[![MIT license](https://img.shields.io/github/license/vieitesss/brex?color=dc1f3a&labelColor=0e0e0e)](LICENSE)
[![BloodPkg](https://bloodpkg.org/badge/vieitesss/brex.svg)](https://bloodpkg.org/pkg/vieitesss/brex/)

</div>

brex shows your Rex sessions in a window of their own, with tabs, splits, floating blocks and a
session picker. Your Rex shortcuts work in it, and it follows your Omarchy theme.

<details>
<summary>Screenshots</summary>

![A failing test in one split, and Claude Code's fix for it in the other](docs/assets/brex.png)

| Open any path on screen: type its letter | then choose what to do with it |
|---|---|
| ![Letters over the start of each path in two terminals](docs/assets/paths.png) | ![A menu beside the chosen path, with Edit, Open, Shell here, Copy and Insert](docs/assets/path-menu.png) |
| **Switch or create sessions** | **Change every setting in one panel** |
| ![The session picker over a session](docs/assets/sessions.png) | ![The settings panel on its Interface page](docs/assets/settings.png) |

**See from any tab when an agent is working**

![A tab running Claude Code, with three dots while it works](docs/assets/tab-working.png)

</details>

## Install

```sh
curl -fsSL https://github.com/vieitesss/brex/releases/latest/download/install.sh | sh
```

This puts brex in `~/.local`, with an entry for your app launcher. Set `BREX_PREFIX` or
`BREX_VERSION` on `sh` to choose another directory or release.

### Requirements

- Linux on x86_64 with glibc 2.38 or newer, Wayland or X11, and a Vulkan driver
- Rex, with its server running on this machine
- The Wayland, XCB, xkbcommon, FreeType, HarfBuzz and Fontconfig libraries, and `fc-match`
- `nvim` and `xdg-open`, to edit and open files from [the path menu](docs/paths.md)

## Use

| Command | Opens |
|---|---|
| `brex` | your last session, or a list to pick one from |
| `brex -s work` | the session `work` |
| `brex -s work -w notes` | its tab `notes` |

The tab under the pointer has a cross at its right end. Click it to close that tab, whether or not
it is the one shown.

brex adds these keys, which your Rex config can change. `shortcut_keys` in
[settings](docs/settings.md) changes `ctrl+shift` on the first six:

| Keys | Do |
|---|---|
| `ctrl+shift+s` | open, create or switch session |
| `ctrl+shift+t` | new tab |
| `ctrl+shift+w` | close the terminal |
| `ctrl+shift+o` | split right |
| `ctrl+shift+e` | split down |
| `ctrl+shift+enter` | zoom the split |
| `ctrl+tab`, `ctrl+shift+tab` | next or previous tab |
| `alt+1` to `alt+9` | go to that tab |
| `ctrl+alt+arrows` | focus the split that way |
| `ctrl+alt+shift+arrows` | resize the split |
| `ctrl+=`, `ctrl+-`, `ctrl+0` | bigger, smaller or default text |
| `ctrl+,` | settings |

A desktop may keep Super keys for itself, as Omarchy does with Super+W.

brex connects to `$REX_SERVER` when it is set to a Unix socket, and to your own Rex server otherwise.

## More

- [Settings](docs/settings.md): every option and its default
- [Paths](docs/paths.md): open, edit or copy any path on screen from the keyboard
- [Development](docs/development.md): build and check brex

## License

[MIT](LICENSE). Releases include wgpu-native, under MIT or Apache 2.0.

brex is an independent project, not affiliated with Superlogical or Blood.
