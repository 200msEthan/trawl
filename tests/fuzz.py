"""Engine-agreement fuzzer: random Trawl programs on both engines, for a set time.

The interpreter defines the language (AGENTS.md), so any program where the native build prints something
different, stops with a different error, or crashes is a compiler bug. A program the interpreter can't finish
within its step limit or time limit is skipped, not counted as a find.

    python tests/fuzz.py [seconds] [seed]      (needs gcc or clang; a find prints the program and exits 1)
"""
import os
import pathlib
import random
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from trawl.cgen import build  # noqa: E402
from trawl.lang import TrawlError, parse  # noqa: E402

STEPS = 20_000
WALL = 20  # seconds per engine run

NUMS = ["0", "1", "2", "3", "5", "7", "10", "-1", "-3", "12", "100", "-100", "64", "4611686018427387903"]
WORDS = ["+", "-", "*", "/", "%", "=", "<", ">", "dup", "drop", "swap", "over", "rot", "depth", ".", ".s",
         "bury", "dig", "digsum", "altsum", "prime", "spf", "factorings", "power", "fold", "drain", ".bed"]
RARE = ["emit", "echo", "hush", "wave", "want", "more", "worlds", ".pearls", "sweep"]


def body(rng, depth, names):
    out = []
    for _ in range(rng.randint(1, 7)):
        k = rng.random()
        if k < 0.35:
            out.append(rng.choice(NUMS))
        elif k < 0.75:
            out.append(rng.choice(WORDS))
        elif k < 0.80:
            out.append(rng.choice(RARE))
        elif k < 0.86 and names:
            out.append(rng.choice(names))
        elif k < 0.93 and depth < 2:
            out += ["if", *body(rng, depth + 1, names)]
            if rng.random() < 0.4:
                out += ["else", *body(rng, depth + 1, names)]
            out.append("then")
        elif depth < 2:
            out += [rng.choice(["1", "3", "5"]), "[", *body(rng, depth + 1, names), "1", "-", "]", "drop"]
    return out


def program(rng):
    names, out = [], []
    for i in range(rng.randint(0, 2)):
        name = f"w{i}"
        out += [":", name, *body(rng, 1, names), ";"]
        names.append(name)
    out += body(rng, 0, names)
    if rng.random() < 0.05:  # now and then, a token in the wrong place
        out.insert(rng.randrange(len(out) + 1), rng.choice(["[", "]", "then", ";", ":", "else", '."']))
    return " ".join(out) + " .s"


def interp(path):
    r = subprocess.run([sys.executable, "-m", "trawl", "run", "--max-steps", str(STEPS), str(path)],
                       capture_output=True, text=True, encoding="utf-8", timeout=WALL, cwd=ROOT)
    return r.returncode, r.stdout, r.stderr.strip()


def native(src, exe, path):
    try:
        build(parse(src, str(path)), str(exe), str(path), opt="-O0")
    except TrawlError as e:
        return 1, "", f"~ {e}"
    r = subprocess.run([str(exe)], capture_output=True, text=True, encoding="utf-8", timeout=WALL)
    return r.returncode, r.stdout, r.stderr.strip()


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else int(time.time())
    if not (os.environ.get("CC") or any(shutil.which(c) for c in ("gcc", "clang", "cc"))):
        sys.exit("fuzz.py needs a C compiler (gcc or clang)")
    print(f"fuzz seed {seed} (rerun: python tests/fuzz.py {seconds:g} {seed})", flush=True)
    rng = random.Random(seed)
    end, runs, skipped = time.time() + seconds, 0, 0
    with tempfile.TemporaryDirectory() as tmp:
        path, exe = pathlib.Path(tmp) / "f.trawl", pathlib.Path(tmp) / ("f.exe" if os.name == "nt" else "f")
        while time.time() < end:
            src = program(rng)
            path.write_text(src + "\n", encoding="utf-8")
            try:
                want = interp(path)
            except subprocess.TimeoutExpired:
                skipped += 1
                continue
            if any(m in want[2] for m in ("the tide never went out", "worlds sank and still no shore", "the tide is stuck", "the sea got too deep")):
                skipped += 1  # interpreter-only checks (SPEC): the native build has no step limit or stuck-loop check
                continue
            if want[0] != 0 and not want[2].startswith("~"):
                print(f"INTERPRETER CRASH (not a ~ error):\n{want[2][-2000:]}\n--- program ---\n{src}\n---")
                sys.exit(1)
            try:
                got = native(src, exe, path)
            except subprocess.TimeoutExpired:
                got = (None, "", f"native build still running after {WALL}s")
            if (got[0] == 0) != (want[0] == 0) or got[1] != want[1] or (want[0] != 0 and got[2] != want[2]):
                print("ENGINES DISAGREE")
                print(f"--- program ---\n{src}\n--- trawl run (exit {want[0]}) ---\n{want[1]}{want[2]}")
                print(f"--- trawl fast (exit {got[0]}) ---\n{got[1]}{got[2]}\n---")
                sys.exit(1)
            runs += 1
    print(f"ok: {runs} random programs gave the same output on both engines ({skipped} skipped: too long to check)")


if __name__ == "__main__":
    main()
