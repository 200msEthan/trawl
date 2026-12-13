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
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OPEN_DAYS = {11, 12}
TIMEOUT = 600
MAX_OUTPUT = 1_000_000  # bytes; an answer is one number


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
    """Every number written in the program, comments left out (a comment can't print anything). Tokens split the way
    Trawl splits them (trawl/lang.py), so the 42 in a word name like a42 or solve-42 isn't a number. Inside `." text"`,
    any digits count, since that text gets printed."""
    found = set()
    code = "\n".join(line.split("#", 1)[0] if '."' not in line else line for line in source.splitlines())
    for token in re.findall(r'\."[^"]*"|\S+', code):  # printed text can run over more than one line
        if token.startswith('."'):
            found.update(str(int(n.replace("_", ""))) for n in re.findall(r"[0-9][0-9_]*", token))
        elif re.fullmatch(r"[+-]?[0-9]+(?:_[0-9]+)*", token):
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


def _stop(proc):
    """Stop the program and everything it started (`trawl fast` runs a compiled program of its own)."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
    else:
        os.killpg(proc.pid, signal.SIGKILL)
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        proc.kill()


def run(path, engine, timeout=TIMEOUT, max_output=MAX_OUTPUT):
    """What the program prints. Output goes to temporary files, not memory, and a program that prints more than
    max_output bytes or runs past timeout seconds is stopped."""
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        proc = subprocess.Popen([sys.executable, "-m", "trawl", engine, str(Path(path).resolve())], stdout=out,
                                stderr=err, cwd=ROOT, env=env, **group)
        end = time.monotonic() + timeout
        while proc.poll() is None:
            if os.fstat(out.fileno()).st_size + os.fstat(err.fileno()).st_size > max_output:
                _stop(proc)
                raise RuntimeError(f"the program printed more than {max_output} bytes. It should print only the answer.")
            if time.monotonic() > end:
                _stop(proc)
                raise subprocess.TimeoutExpired(proc.args, timeout)
            time.sleep(0.05)
        if os.fstat(out.fileno()).st_size + os.fstat(err.fileno()).st_size > max_output:  # it may have ended between looks
            raise RuntimeError(f"the program printed more than {max_output} bytes. It should print only the answer.")
        out.seek(0)
        err.seek(0)
        text = out.read(max_output).decode("utf-8", "replace")
        if proc.returncode != 0:
            raise RuntimeError((text + err.read(max_output).decode("utf-8", "replace")).strip()[-400:])
        return text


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
