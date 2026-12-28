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

## On the Raspberry Pi (arm64, Debian 12)

The Pi's GPU allows 4 storage buffers per shader stage and Blood's `ui` needs 6,
so brex must draw in software there. The untracked `mise.local.toml` sets that
(`VK_DRIVER_FILES`), Clang 19 (`BREX_CLANG`) and a `jq` newer than Debian's.
Run everything through `mise`, or brex opens no window and 3 tests fail.

Can be tested:

- `mise run check`: typecheck, lint, unused code and every test.
- `mise exec -- blood build -o brex`, a native arm64 build.
- The app window, with the `verify-brex` skill in its hidden sway. Run its
  `drive` through `mise exec --`, which passes the software driver on.

Cannot be tested; say so when a change touches it, and leave it to an x86_64
desktop. CI doesn't cover it either, except packaging, and only on a release tag:

- Drawing on a real GPU, and how fast or smooth it is: software drawing says
  nothing about either.
- `mise run package`, `mise run install`, `install.sh`, `tools/get-wgpu` and the
  release archive, which are x86_64 only.
