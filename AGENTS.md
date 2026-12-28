This is a Blood package (`package.blood` + `.blood` files).
Run `blood guide` for syntax/laws, `blood guide std` for typed stdlib
signatures, and `blood guide list` for all topics. After edits run `mise run
check`, which typechecks, lints, checks for unused code and tests; lint must
report 0 findings. The pre-commit hook runs `mise run check`. Run every other
Blood command through `mise exec --`: a long-lived shell can keep an older
version on `PATH`.

Before reporting a change, check its diff against `CODING_STANDARDS.md`.

Write code that reads easily. Group the lines that do one thing, and put a blank
line between groups: a function longer than a few lines shouldn't be one solid
block. Groups don't need a comment each: comment only what the code can't say,
such as why it does something. Split a function that does several jobs, and name
bare numbers: `ESC`, not `27`.
