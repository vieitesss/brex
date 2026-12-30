On the Raspberry Pi (arm64), read `docs/raspberry-pi.md` before running
anything. Without its setup, brex opens no window and 3 tests fail.

This is a Blood package (`package.blood` + the `.blood` files in `src/`).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib
signatures, and `blood guide list` for all topics. After edits run `mise run
check`, which typechecks, lints, checks for unused code and tests; lint must
report 0 findings. The pre-commit hook runs `mise run check`, and a merge also
runs `mise run check-fonts`, the tests with GitHub's fonts. Run every other
Blood command through `mise exec --`; a long-lived shell can keep an older
version on `PATH`. Run one `blood` command at a time in a worktree. Two at once
cancel each other with "source was superseded by a newer owner", and the
`mise run` checks wait for their turn by themselves.

Find code by symbol. `blood map FILE` outlines a file; narrow big ones with
`blood map --names --kind fn FILE` for function names. `blood show` prints a
symbol's or test's source, as in `blood show Splits.draw` or
`blood show 'Escape closes the menu'`. Pass `--sig` for the signature and
`--callers` for callers with file and line. Read a line range only for what
these don't show.

Tests build sessions, layouts and Rex's replies with the helpers in
`src/rex/rex.blood` (`test_session`, `test_view`, `test_layers_view`, `test_split`,
`test_reply`), and colors with `test_colors` in `src/look/theme.blood`.

Before reporting a change, check its diff against `CODING_STANDARDS.md`.
