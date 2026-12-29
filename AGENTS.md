On the Raspberry Pi (arm64), read `docs/raspberry-pi.md` before running
anything. Without its setup, brex opens no window and 3 tests fail.

This is a Blood package (`package.blood` + `.blood` files).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib
signatures, and `blood guide list` for all topics. After edits run `mise run
check`, which typechecks, lints, checks for unused code and tests; lint must
report 0 findings. The pre-commit hook runs `mise run check`. Run every other
Blood command through `mise exec --`: a long-lived shell can keep an older
version on `PATH`.

Find code by symbol. `blood map FILE` outlines a file, and `blood show SYMBOL`
prints one symbol's source, as in `blood show Splits.draw`. `blood show --sig`
prints only the signature, and `--callers` lists callers with file and line. A
big file's map is long, so narrow it: `blood map --names --kind fn FILE`
lists only function names. Read a range of lines only for what these don't
show.

Tests build sessions, layouts and Rex's replies with the helpers in
`rex.blood` (`test_session`, `test_view`, `test_layers_view`, `test_split`,
`test_reply`), and colors with `test_colors` in `theme.blood`.

Before reporting a change, check its diff against `CODING_STANDARDS.md`.

Write code that reads easily. Group the lines that do one thing, and put a blank
line between groups: a function longer than a few lines shouldn't be one solid
block. Groups don't need a comment each: comment only what the code can't say,
such as why it does something. Split a function that does several jobs, and name
bare numbers: `ESC`, not `27`.
