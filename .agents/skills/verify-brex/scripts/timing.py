"""Times brex from process start to sway mapping its window."""
import json
import os
import select
import signal
import statistics
import subprocess
import sys
import time
from contextlib import contextmanager

ROUNDS = 10
WARMUP = 1
WAIT_NEW_S = 8.0
WAIT_CLOSE_S = 5.0
POLL_S = 0.1


class Stopped(BaseException):
    """SIGTERM stop, so cleanup runs and main can print one line."""

    def __init__(self, signum):
        super().__init__(signum)
        self.signum = signum


class TimingError(Exception):
    pass


def on_term(signum, frame):
    raise Stopped(signum)


@contextmanager
def sigterm_deferred():
    previous = signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGTERM})
    try:
        yield
    finally:
        signal.pthread_sigmask(signal.SIG_SETMASK, previous)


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

    def wait(self, change, matches, timeout, watch=None):
        deadline = time.monotonic() + timeout
        while True:
            line = self._read_line(deadline, watch)
            event = json.loads(line)
            container = event.get("container") or {}
            if event.get("change") == change and matches(container.get("pid")):
                return container.get("pid")

    def _read_line(self, deadline, watch):
        while b"\n" not in self.buf:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError("timed out waiting for a sway window event")
            ready, _, _ = select.select(
                [self.proc.stdout], [], [], min(remaining, POLL_S)
            )
            if watch:
                watch()
            if not ready:
                continue
            chunk = os.read(self.proc.stdout.fileno(), 65536)
            if not chunk:
                raise RuntimeError("swaymsg event stream ended")
            self.buf += chunk

        line, self.buf = self.buf.split(b"\n", 1)
        return line

    def close(self):
        with sigterm_deferred():
            self.proc.terminate()
            try:
                self.proc.wait(timeout=WAIT_CLOSE_S)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait()


def in_group(pid, group):
    if not isinstance(pid, int):
        return False
    try:
        return os.getpgid(pid) == group
    except ProcessLookupError:
        return False


def group_alive(group):
    try:
        os.killpg(group, 0)
    except ProcessLookupError:
        return False
    return True


def stop(proc):
    group = proc.pid
    with sigterm_deferred():
        try:
            os.killpg(group, signal.SIGTERM)
        except ProcessLookupError:
            return
        deadline = time.monotonic() + WAIT_CLOSE_S
        while time.monotonic() < deadline:
            proc.poll()
            if not group_alive(group):
                return
            time.sleep(0.02)
        try:
            os.killpg(group, signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.wait()


def measure(label, binary, env, events):
    started = time.perf_counter()
    proc = subprocess.Popen(
        [binary],
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    try:
        try:
            window_pid = events.wait(
                "new",
                lambda pid: in_group(pid, proc.pid),
                WAIT_NEW_S,
                watch=lambda: check_exited(label, binary, proc),
            )
        except TimeoutError:
            raise TimingError(
                f"{label} {binary}: no window appeared within {WAIT_NEW_S:g} s"
            ) from None
        elapsed = (time.perf_counter() - started) * 1000.0
    finally:
        stop(proc)

    try:
        events.wait("close", lambda pid: pid == window_pid, WAIT_CLOSE_S)
    except TimeoutError:
        raise TimingError(
            f"{label} {binary}: window {window_pid} did not close "
            f"within {WAIT_CLOSE_S:g} s"
        ) from None
    return elapsed


def check_exited(label, binary, proc):
    status = proc.poll()
    if status is not None and not group_alive(proc.pid):
        raise TimingError(
            f"{label} {binary}: no window appeared; process exited with status {status}"
        )


def main():
    if len(sys.argv) != 3:
        print("usage: timing.py THIS_BREX OTHER_BREX", file=sys.stderr)
        return 2

    signal.signal(signal.SIGTERM, on_term)
    builds = [("this", sys.argv[1]), ("other", sys.argv[2])]
    env = dict(os.environ)
    env.pop("DISPLAY", None)
    results = {label: [] for label, _ in builds}
    try:
        events = WindowEvents(env)
        try:
            for round_index in range(WARMUP + ROUNDS):
                for label, binary in builds:
                    elapsed = measure(label, binary, env, events)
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
    except Stopped as stopped:
        print(
            f"timing: stopped by {signal.Signals(stopped.signum).name}",
            file=sys.stderr,
        )
        return 128 + stopped.signum
    except (TimingError, TimeoutError, RuntimeError) as error:
        print(f"timing: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
