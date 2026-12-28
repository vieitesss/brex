"""Times brex from process start to sway mapping its window."""
import json
import os
import select
import statistics
import subprocess
import sys
import time

ROUNDS = 10
WARMUP = 1
WAIT_NEW_S = 8.0
WAIT_CLOSE_S = 5.0


class WindowEvents:
    """Reads sway window events from a `swaymsg -t subscribe` process."""

    def __init__(self, env):
        self.proc = subprocess.Popen(
            ["swaymsg", "-m", "-r", "-t", "subscribe", '["window"]'],
            stdout=subprocess.PIPE,
            env=env,
            bufsize=0,
        )
        self.buf = b""

    def wait(self, change, pid, timeout):
        deadline = time.monotonic() + timeout
        while True:
            line = self._read_line(deadline)
            event = json.loads(line)
            container = event.get("container") or {}
            if event.get("change") == change and container.get("pid") == pid:
                return

    def _read_line(self, deadline):
        while b"\n" not in self.buf:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError("timed out waiting for a sway window event")
            ready, _, _ = select.select([self.proc.stdout], [], [], remaining)
            if not ready:
                raise TimeoutError("timed out waiting for a sway window event")
            chunk = os.read(self.proc.stdout.fileno(), 65536)
            if not chunk:
                raise RuntimeError("swaymsg event stream ended")
            self.buf += chunk

        line, self.buf = self.buf.split(b"\n", 1)
        return line

    def close(self):
        self.proc.terminate()
        try:
            self.proc.wait(timeout=WAIT_CLOSE_S)
        except subprocess.TimeoutExpired:
            self.proc.kill()
            self.proc.wait()


def stop(proc):
    if proc.poll() is not None:
        return
    proc.terminate()
    try:
        proc.wait(timeout=WAIT_CLOSE_S)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()


def measure(binary, env, events):
    started = time.perf_counter()
    proc = subprocess.Popen(
        [binary], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
    )
    try:
        events.wait("new", proc.pid, WAIT_NEW_S)
        elapsed = (time.perf_counter() - started) * 1000.0
    finally:
        stop(proc)

    events.wait("close", proc.pid, WAIT_CLOSE_S)
    return elapsed


def main():
    if len(sys.argv) != 3:
        print("usage: timing.py THIS_BREX OTHER_BREX", file=sys.stderr)
        return 2

    builds = [("this", sys.argv[1]), ("other", sys.argv[2])]
    env = dict(os.environ)
    env.pop("DISPLAY", None)
    events = WindowEvents(env)
    results = {label: [] for label, _ in builds}
    try:
        for round_index in range(WARMUP + ROUNDS):
            for label, binary in builds:
                elapsed = measure(binary, env, events)
                if round_index >= WARMUP:
                    results[label].append(elapsed)
    finally:
        events.close()

    for label, binary in builds:
        values = results[label]
        print(
            f"{label} {binary}  median {statistics.median(values):.0f} ms, "
            f"min {min(values):.0f}, max {max(values):.0f}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
