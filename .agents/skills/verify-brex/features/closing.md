# Closing

What a close does is set in brex's settings file: whether brex asks first, and what happens when a
session runs out of tabs. The question is a panel over the dimmed session with what would close
("Close tab NAME?" or "Close split?"), up to three running programs and how many more, and "Cancel" and
"Close".

## Sub-features

- `confirm-never` closes at once.
- `confirm-automatic`, the default, asks when a program other than a shell runs in what would close, a shell
  runs a script or a `-c` command there (read from `/proc`), or brex doesn't know yet what runs
  there. A shell at its prompt, nested ones included, closes at once.
- `confirm-always` asks every time.
- `confirm-answer` takes Enter for the chosen button (at first Close), Escape, the arrows, Tab and
  clicks; a click outside the panel cancels.
- `last-tab-close` removes a session that runs out of tabs (see tabs.md), the default.
- `last-tab-keep` gives it a new tab in the folder of the tab that closed, or home.

## How to get to it (user POV)

- Write `confirm_close = "never" | "automatic" | "always"` and
  `last_tab = "close_session" | "keep_session"` in `~/.config/brex/settings.toml`.
- Close a block with ctrl+shift+w or its header's button, and a tab with the key bound to
  `client.tab.close` (ctrl+space x here).

## Driving it with drive

Preconditions: the README's baseline. The settings file is the run's own, never the user's:

    f=/tmp/brex-verify-$UID/$RUN/home/.config/brex/settings.toml
    mkdir -p "$(dirname "$f")"
    printf 'confirm_close = "always"\n' > "$f"

brex reads it within about a second. For a light theme, copy
`/usr/share/omarchy/themes/catppuccin-latte/colors.toml` to
`home/.local/state/omarchy/current/theme/` before `$d open`.

- **Ask.** Open a session, run `sleep 300`, run `$d key -M ctrl -M shift -k w -m shift -m ctrl`,
  `$d shot ask`. The panel names `sleep`, and `$d view alpha` is as before.
- **Held back.** `$d key zzz`, `$d key -k Escape`, `$d capture alpha`: no `zzz`.
- **Close.** Ask again and press Return; `$d view alpha` has one block or tab less.
- **Keep.** With `last_tab = "keep_session"`, `cd /usr` and `exit` in a session's only shell.
  `$d rex ls` still lists it, `$d view alpha` has one tab, and `pwd` in it says `/usr`.

The panel is 340 points wide in the Compact density (380 Comfortable), centered, 44 points under
the top (50). "Close" is the right-hand button at its bottom and "Cancel" the one before it; take
click points from the screenshot.

## Gotchas

- A terminal brex hasn't asked Rex about yet shows as `unknown program`. brex asks about one
  terminal a pass, so wait a second after opening tabs before expecting "automatic" not to ask.
- With one tab, closing it under `close_session` removes the session: keep a second tab, or a
  second session, when a check needs one left.

## Can't reach

- A click from a second brex window on the same session: `drive` runs one window per instance.
