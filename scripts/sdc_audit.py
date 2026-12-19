#!/usr/bin/env python3
"""Check direct, line-oriented declarations in the checked-in SDC templates.

This is not a Tcl interpreter and does not evaluate sourced or generated commands.
"""
import math
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
FILES = [
    "constraints/astra_chip.sdc",
    "constraints/modes/functional.sdc",
    "constraints/modes/scan_shift.sdc",
    "constraints/modes/scan_capture.sdc",
]
PERIOD = re.compile(r"(?:^|\s)-period[ \t]+(\S+)")
NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")
RESET_FROM = re.compile(
    r"(?:^|\s)-from[ \t]+\[get_ports[ \t]+"
    r"(?:rst_ni|\{[ \t]*rst_ni[ \t]*\}|\"rst_ni\")[ \t]*\]"
)


def declarations(text):
    # Join conventional Tcl line continuations before skipping comment commands.
    text = re.sub(r"\\\n[ \t]*", " ", text)
    for line in text.splitlines():
        parts = line.strip().split(maxsplit=1)
        if not parts:
            continue
        head, *tail = parts
        if not head.startswith("#"):
            yield head, tail[0].removesuffix(";").rstrip() if tail else ""


def valid_clock(args):
    periods = PERIOD.findall(args)
    if len(periods) != 1 or not NUMBER.fullmatch(periods[0]):
        return False
    value = float(periods[0])
    return math.isfinite(value) and value > 0


def main():
    failed = []
    for rel in FILES:
        path = ROOT / rel
        if not path.is_file():
            failed.append(f"missing {rel}")
            continue
        commands = list(declarations(path.read_text()))
        clocks = [args for head, args in commands if head == "create_clock"]
        if not clocks:
            failed.append(f"{rel}: missing create_clock")
        elif not any(valid_clock(args) for args in clocks):
            failed.append(f"{rel}: missing positive finite clock period on create_clock")
        if rel.endswith(("/functional.sdc", "/astra_chip.sdc")):
            for head, label in (("set_input_delay", "input delay"),
                                ("set_output_delay", "output delay")):
                if not any(command == head and args for command, args in commands):
                    failed.append(f"{rel}: missing {label}")
            if not any(head == "set_false_path" and RESET_FROM.search(args)
                       for head, args in commands):
                failed.append(f"{rel}: missing reset exception from rst_ni")
    if failed:
        print("SDC AUDIT FAIL")
        for problem in failed:
            print(" -", problem)
        return 1
    print(f"SDC audit PASS: {len(FILES)} constraint files checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
