---
name: showcase-brex
description: Stages and captures brex on the live Hyprland desktop (private Rex server, real theme/shell/wallpaper, isolated workspace) as screenshots, video, or frames from video. Use when asked to showcase brex, capture how brex looks right now, record a brex demo or workflow, or take screenshots of a specific brex feature.
---

# Showcase brex

Captures how the current checkout of `brex` looks and behaves on the live Hyprland desktop: your real Omarchy theme, wallpaper, fonts, shell, and `nvim`, backed by a **private Rex server** and ephemeral shell history so your own sessions and history stay untouched.

`scripts/stage` owns the build, private server, Hyprland workspace switch, floating window framing, focus guards, capture, and restore:

```sh
s=.agents/skills/showcase-brex/scripts/stage   # from the repo root
$s help                                        # all commands
```

Output lands in `.agents/reports/showcase/<RUN>-<DATE>/` by default. Never overwrite `docs/assets/` unless the user asks.

## Workflow

1. **Confirm scope and format from the request.**
   - **Scope**: full workflow (end-to-end story in `~/orbit`) or concrete feature (minimal realistic state for that feature).
   - **Format**: direct screenshots (`stage shot`), video (`stage rec-start` / `stage rec-stop`), or screenshots extracted from video (`stage frame`) for mid-motion moments (gliding splits, working dots, live setting changes).
   - **Real AI agent**: use the fast scripted demo by default; run a real agent (e.g., `claude`) inside brex only when the user asks.

2. **Stage the environment.**
   ```sh
   $s up                    # builds brex, private Rex server, ~/orbit with one failing test
   # pass --fixed if the demo doesn't need the failing test
   $s new orbit             # creates the demo session in ~/orbit
   $s open -s orbit         # switches to workspace 9, floats & centers brex, parks cursor
   ```
   Wait ~1 s after `open` before typing so the shell prompt settles.

3. **Drive and capture.**
   - **Concrete feature**: populate realistic content in `~/orbit` (never blank shells), trigger the feature via real keys/hover, and capture it. Consult `.agents/skills/verify-brex/features/` for feature-specific keys and states.
   - **Full workflow** (default story, customize if the user asks):
     1. Run `python3 tests/test_planet.py` (fails on `src/planet.py:13`).
     2. Split right (`ctrl+shift+o`), inspect or fix `src/planet.py` (e.g., `nvim` or scripted edit; `claude` only if asked).
     3. Open a second tab (`ctrl+shift+t`), run `eza --tree --icons` or a background working state (below), then switch back (`ctrl+shift+tab`) so the tab bar shows active status.
     4. Open the path picker (`ctrl+space f`), select `src/planet.py:13`, open in `nvim` (`e`), close `:q`, focus left (`ctrl+alt+left`), re-run `python3 tests/test_planet.py` (passes).
     5. Open session picker (`ctrl+shift+s`, after creating a second session like `$s new website`), then settings (`ctrl+,`) to show live-applied options.
   - Use `stage type TEXT 0` for fast screenshot setup and `stage type TEXT 42` for natural typing cadence during video takes.
   - Use `stage shot NAME` for the 16:9 wallpaper+window frame, or `stage shot NAME --window` for a tight window crop.
   - Always `stage park` after `stage hover` unless the hover state itself is what you are capturing (e.g., tab popup or tab close cross).

4. **Restore the desktop immediately.**
   ```sh
   $s down
   ```
   Run `$s down` as soon as capture finishes — and on any failure — before inspecting images or editing video. It stops any recorder, closes the staged window, returns Hyprland to the user's original workspace, stops the private Rex server, and deletes `~/orbit` (only if staged by `stage`), while keeping `.agents/reports/showcase/...`.

5. **Inspect every deliverable before reporting.**
   - Read every saved PNG (or extracted frames of any MP4) with `read_file`.
   - Check for clipped text, blank prompts, leaked `/tmp/` paths, wrong focus, or stray cursor. Re-capture if anything looks off.
   - Report the exact saved paths (and remind the user before committing to `docs/assets/` if Superlogical's Rex icons, personal paths, or wallpaper are visible).

## Reference

### Useful keys and states
- **Splits & tabs**: `ctrl+shift+o` (split right), `ctrl+shift+e` (split down), `ctrl+shift+enter` (zoom), `ctrl+shift+t` (new tab), `ctrl+tab` / `ctrl+shift+tab` (switch tab), `ctrl+alt+arrows` (focus split).
- **Panels**: `ctrl+shift+s` (session picker), `ctrl+,` (settings; `Tab` moves between sidebar and rows), `ctrl+space f` (Rex path labels).
- **Working dots on a background tab** (without running a real agent):
  ```sh
  $s key "clear; sh -c \"printf '\\\\033]0;release build\\\\007\\\\033]7501;state=working\\\\a'; sleep 90\"" -k Return
  ```
- **Done state / failed state**: Rex updates tab state via OSC 7501 (`state=done`, `state=working`).

### Safety rules
- Never run plain `rex` or `brex` against the user's live server; always use `$s rex` and `$s open`.
- `stage key` and `stage type` check that the staged brex window is focused before sending `wtype` input; if focus moved, stop and run `$s down` rather than retrying blindly.
- `stage up` refuses to touch an existing `~/orbit` unless it carries `.brex-showcase`; pass `--project DIR` if `~/orbit` is occupied.
