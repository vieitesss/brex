# Coding standards

Rules a reviewer can check in a diff.

## Reading

- **Group lines.** Group the lines that do one thing, with a blank line between groups: a function longer than a few lines isn't one solid block.
- **One job per function.** Split a function that does several jobs.
- **Comment only what the code can't say**, such as why it does something. A group doesn't need a comment of its own.
- **Name bare numbers:** `ESC`, not `27`.

## Structure

- **One step, one place.** When two or more call sites run the same sequence of calls, move the sequence into one function and call it from each site.
- **One owner per value.** Store a constant, size or flag in one place and pass it to a module by one route. Keep no copy that has to stay in sync.

## Types

- **Types say only what can happen.** Use an enum when fields can't vary on their own, and `Option` in place of a sentinel such as `""`. Delete an enum that maps one-to-one onto another.
- **Return a terminal on its own.** On the loop's path, never clone a `Terminal`, `Slot`, `Splits`, `Contents` or `Live`, or return one inside a tuple or `Option`: Blood copies its whole scrollback.

## Visibility

- **Public means used in production.** Mark an item `pub` only when production code outside its file uses it. Put a test in the file whose private code it tests. Inline a function whose body only forwards to another.

## Tests

- **Re-guard dropped assertions.** For each assertion `tools/dropped-asserts` lists, the report or pull request names the test that guards it now and shows that test failing when the guarded code is broken.
- **Any font.** `mise run check-fonts` passes too: give text room to spare, or measure it with the window, before asserting what is drawn, cut or placed.
