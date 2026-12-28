# Raspberry Pi (arm64, Debian 12)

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
