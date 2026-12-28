"""A virtual mouse for the hidden sway. Reads commands, one per line, from the FIFO in argv[1].

move X Y | down | up | rdown | rup | mdown | mup | wheel N | hwheel N   (positive N: down, right)
"""
import json
import os
import socket
import struct
import subprocess
import sys
import time

BUTTONS = {
    "down": (0x110, 1), "up": (0x110, 0),
    "rdown": (0x111, 1), "rup": (0x111, 0),
    "mdown": (0x112, 1), "mup": (0x112, 0),
}
AXES = {"wheel": 0, "hwheel": 1}
NOTCH = 15  # what one wheel notch scrolls, in Wayland axis units

DISPLAY, REGISTRY, SYNC, MANAGER, POINTER = 1, 2, 3, 4, 5
INTERFACE = "zwlr_virtual_pointer_manager_v1"

sock = socket.socket(socket.AF_UNIX)
sock.connect(os.environ["WAYLAND_DISPLAY"])


def request(obj, opcode, *parts):
    body = b"".join(parts)
    sock.sendall(struct.pack("<IHH", obj, opcode, 8 + len(body)) + body)


def uint(v):
    return struct.pack("<I", v)


def string(text):
    raw = text.encode() + b"\0"
    return uint(len(raw)) + raw + b"\0" * (-len(raw) % 4)


def now():
    return uint(int(time.monotonic() * 1000) & 0xFFFFFFFF)


def output_size():
    outputs = json.loads(subprocess.check_output(
        ["swaymsg", "-t", "get_outputs", "-r"], text=True
    ))
    output = next((o for o in outputs if o.get("focused")), outputs[0])
    rect = output["rect"]
    return rect["width"], rect["height"]


def read_globals():
    buf, names = b"", {}
    while True:
        buf += sock.recv(65536)
        while len(buf) >= 8:
            obj, opcode, size = struct.unpack("<IHH", buf[:8])
            if len(buf) < size:
                break
            body, buf = buf[8:size], buf[size:]
            if obj == REGISTRY and opcode == 0:
                name, length = struct.unpack("<II", body[:8])
                names[body[8:8 + length - 1].decode()] = name
            if obj == SYNC:
                return names


request(DISPLAY, 1, uint(REGISTRY))
request(DISPLAY, 0, uint(SYNC))
request(REGISTRY, 0, uint(read_globals()[INTERFACE]), string(INTERFACE), uint(1), uint(MANAGER))
request(MANAGER, 0, uint(0), uint(POINTER))
print("ready", flush=True)

# Opened for writing too, so it never ends when a writer closes it.
with os.fdopen(os.open(sys.argv[1], os.O_RDWR), "rb", buffering=0) as fifo:
    for raw in fifo:
        words = raw.decode().split()
        if not words:
            continue

        try:
            if words[0] == "move":
                x, y = int(words[1]), int(words[2])
                width, height = output_size()
                request(POINTER, 1, now(), uint(x), uint(y), uint(width), uint(height))
            elif words[0] in BUTTONS:
                code, state = BUTTONS[words[0]]
                request(POINTER, 2, now(), uint(code), uint(state))
            elif words[0] in AXES:
                notches = int(words[1])
                scroll = struct.pack("<ii", NOTCH * 256 * notches, notches)
                request(POINTER, 5, uint(0))
                request(POINTER, 7, now(), uint(AXES[words[0]]), scroll)
            else:
                print("unknown command:", raw, file=sys.stderr, flush=True)
                continue
        except (IndexError, ValueError, struct.error) as error:
            line = raw.decode().strip()
            print(f"bad command: {line}: {error}", file=sys.stderr, flush=True)
            continue
        request(POINTER, 4)
