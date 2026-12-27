# Terminal

The window shows the focused block's terminal. The user types in it, scrolls back with the wheel or
the scrollbar, selects text with the mouse, and copies and pastes.

## Sub-features

- `term-type` sends keys to the program and shows its output.
- `term-wheel` scrolls through earlier output.
- `term-bar` scrolls by dragging the scrollbar.
- `term-copy` copies the selected text.
- `term-paste` pastes the clipboard.

## How to get to it (user POV)

- Open a session with `brex window NAME`, or from the picker.
- Turn the wheel over the text, or drag the bar at the right edge.
- Drag over text and press ctrl+shift+c; press ctrl+shift+v to paste.

## Driving it with drive

Preconditions:

- The baseline, then `$d open alpha`.

- **Type.** Run `$d key "clear; seq 1 300; echo SELECTME word" -k Return`, then `$d capture alpha` and `$d shot typed`. The last lines are `300`, `SELECTME word` and the prompt.
- **Wheel up.** Run `$d pointer move 400 300`, then `$d pointer wheel -1` five times, then `$d shot wheel-up`. The rows end well before `300`, and the bar's thumb is higher.
- **Wheel down.** Run `$d pointer wheel 1` seven times, then `$d shot wheel-down`. The prompt is back.
- **Copy.** Run `$d pointer move 12 648`, `$d pointer down`, `$d pointer move 30 648`, `$d pointer move 50 648`, `$d pointer move 70 648`, `$d pointer up`, `$d shot selected`, `$d key -M ctrl -M shift -k c -m shift -m ctrl`, `$d clip`. It prints `SELECTME`.
- **Drag the bar.** Run `$d pointer move 992 650`, `$d pointer down`, `$d pointer move 992 500`, `$d pointer move 992 60`, `$d pointer up`, `$d shot bar-top`. The first row is `1`.
- **Paste.** Run `$d clip-set "echo pasted-text"`, `$d key -M ctrl -M shift -k v -m shift -m ctrl`, `$d key -k Return`, `$d capture alpha`. It ends with `pasted-text` and a prompt.

## Gotchas

- The wheel does nothing until the mouse has moved over a newly opened window. Move it first.
- `$d capture` reads Rex, which doesn't know how far the window is scrolled. Only a screenshot proves
  scrolling.
- The copy step needs `SELECTME` at y 648, the row above the prompt when the screen is full. Check
  `$d shot` if the clipboard is wrong.
- The shell is the account's login shell with an empty config and the prompt `$ `.
