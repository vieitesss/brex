# Development

You need [mise](https://mise.jdx.dev), Clang 19 or newer, and the development packages of the
libraries [brex needs](../README.md#requirements). `sudo tools/get-wgpu` installs the version of wgpu-native that brex draws with.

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
