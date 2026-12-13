"""Check a Twelve Days of Unsolved answer.

    python advent/check.py advent/solutions/day01/YOUR-GITHUB-NAME.trawl
    python advent/check.py --run advent/solutions/day01/YOUR-GITHUB-NAME.trawl   # no C compiler? use the interpreter

The folder name says which day it is. The program runs with `trawl fast` (or `trawl run`), and what it prints is
compared with that day's answer. answers.json keeps only a fingerprint (a SHA-256 hash) of each answer, so reading it
doesn't give anything away. A program that just types the answer in doesn't count: the program has to find it.
Days 11 and 12 are unsolved, so there is nothing to compare with. Those get checked by hand.
"""

import argparse
import hashlib
import json
import os
import re
import signal
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OPEN_DAYS = {11, 12}
TIMEOUT = 600


def fingerprint(day, answer):
    return hashlib.sha256(f"trawl-advent-2026/day{day}/{answer}".encode()).hexdigest()


def answers():
    return {int(k): v for k, v in json.loads((HERE / "answers.json").read_text(encoding="utf-8")).items()}


def day_of(path):
    m = re.fullmatch(r"day(\d\d)", Path(path).parent.name)
    if not m:
        raise ValueError(f"put the program in a folder named after its day, like advent/solutions/day01/ (not {Path(path).parent.name}/)")
    return int(m.group(1))


def numbers_in(source):
    """Every number written in the program, comments left out (a comment can't print anything)."""
    found = set()
    for line in source.splitlines():
        if '."' not in line:
            line = line.split("#", 1)[0]
        # A whole number only: the 42 in a word name like a42 isn't a number.
        for token in re.findall(r"(?<![\w])[+-]?[0-9][0-9_]*(?![\w])", line):
            found.add(str(int(token.replace("_", ""))))
    return found


def verdict(day, source, output, known):
    """(passed, message) for a program's source and what it printed."""
    if day in OPEN_DAYS:
        return True, f"day {day} is unsolved, so there's nothing to compare with. Open a pull request and we'll check it by hand."
    want = known[day]
    if any(fingerprint(day, n) == want for n in numbers_in(source)):
        return False, "the answer is typed into the program. The program has to find it."
    got = output.strip()
    if fingerprint(day, got) == want:
        return True, f"right! Day {day} is yours."
    return False, f"not this time: the program printed {got[:80]!r}."


def run(path, engine, timeout=TIMEOUT):
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    # Own process group, so a timeout also stops the compiled program `trawl fast` starts, not just Python.
    group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    proc = subprocess.Popen([sys.executable, "-m", "trawl", engine, str(Path(path).resolve())], stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, encoding="utf-8", cwd=ROOT, env=env, **group)
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
        else:
            os.killpg(proc.pid, signal.SIGKILL)
        try:
            proc.communicate(timeout=10)
        except subprocess.TimeoutExpired:  # something outside the group still holds the pipes; stop waiting
            proc.kill()
        raise
    if proc.returncode != 0:
        raise RuntimeError((out + err).strip()[-400:])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("program")
    ap.add_argument("--run", action="store_true", help="use the interpreter (trawl run) instead of trawl fast")
    args = ap.parse_args()
    path = Path(args.program)
    try:
        day = day_of(path)
        if day not in OPEN_DAYS and day not in answers():
            raise ValueError(f"there's no day {day}. The days go from 1 to 12.")
        output = "" if day in OPEN_DAYS else run(path, "run" if args.run else "fast")
    except subprocess.TimeoutExpired:
        sys.exit(f"~ no answer after {TIMEOUT} seconds. Try trawl fast, or a smarter search.")
    except (ValueError, RuntimeError, OSError) as e:
        sys.exit(f"~ {e}")
    ok, message = verdict(day, path.read_text(encoding="utf-8"), output, answers())
    print(message if ok else f"~ {message}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
