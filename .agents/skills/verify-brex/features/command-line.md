# Command line

Without a window, `brex` lists the sessions and `brex NAME` shows a session's terminal inside the
terminal it runs in. Ctrl+] leaves it and the session keeps running.

## Sub-features

- `cli-list` prints each session's name and ID.
- `cli-attach` shows the session's terminal and sends it keys.
- `cli-leave` leaves with ctrl+], giving the shell back as it was.
- `cli-pipe` only shows output when it isn't run in a terminal.
- `cli-error` names a problem on stderr and exits 1.

## How to get to it (user POV)

- Run `brex` in a terminal.
- Run `brex NAME` in a terminal, or with its output sent elsewhere.

## Driving it with drive

Preconditions:

- The baseline. No window is needed.
- `B=/tmp/brex-verify-$UID/${RUN:-default}/brex`

- **List.** Run `$d log cli cli`. It exits 0 and prints `alpha`, `beta` and `gamma` with their IDs, matching `$d rex ls`.
- **Attach.** Run `$d tmux new-session -d -s tui -x 100 -y 30 /bin/sh`, then `$d tmux send-keys -t tui "$B beta" Enter`, then after a second `$d tmux send-keys -t tui "echo from-tui" Enter`. Both `$d tmux capture-pane -p -t tui` and `$d capture beta` show `from-tui`.
- **Leave.** Run `$d tmux send-keys -t tui C-]`, then `$d tmux send-keys -t tui "echo left=\$?" Enter`, then `$d log cli tmux capture-pane -p -t tui`. It shows `left=0`, and `$d rex ls` still lists `beta`.
- **Without a terminal.** Run `$d log cli cli beta`. It prints the terminal's screen and keeps following it until the 5-second limit, so it exits 124.
- **Unknown session.** Run `$d log cli cli nope`. It exits 1 and says `no session named nope`.

## Gotchas

- `$d cli` has no terminal. Use `$d tmux` to prove anything about keys.
- `tmux` here runs on a private socket. Never use the user's.
- Exit 124 is the helper's time limit, not brex failing.
