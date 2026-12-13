"""Day 12 team hunt: search one lane for A343507 a(13) and keep a receipt for every chunk.

    python advent/lane.py 7                # search lane 7, one chunk at a time
    python advent/lane.py 7 --workers 4    # four chunks at once (use about one per core)

The window above a(12) = 1,490,709,825,264, up to 10^14, is cut into 2,463 chunks of 40 billion numbers: chunk k is
(1490709825264 + 40e9*k, 1490709825264 + 40e9*(k+1)], and the last one stops at 10^14. These are exactly the chunks
our own hunt uses (connabyss/trawl issue 127). A lane is 10 chunks, counted down from the top: lane 1 is chunks 2453
to 2462, lane 2 is 2443 to 2452, and so on. Our hunt walks up from the bottom, so lanes from the top don't overlap it.

Each chunk runs `trawl fast` on examples/a343507.trawl with --receipt, and lands in advent/hunt/laneNNN/. Stop it
any time and start it again: finished chunks are skipped. A chunk prints 0 when it holds no a(13), and the number
otherwise. Turn the receipts in with a pull request (see advent/day12.md).
"""

import argparse
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
M, BASE, CHUNK, CAP = 13, 1490709825264, 40_000_000_000, 10**14
NCHUNKS = (CAP - BASE + CHUNK - 1) // CHUNK        # 2463, chunks 0 .. 2462
LANE = 10
LANES = (NCHUNKS + LANE - 1) // LANE               # 247; the last one is the 3 leftover chunks at the bottom


def chunks_of(lane):
    if not 1 <= lane <= LANES:
        raise ValueError(f"lanes go from 1 to {LANES}")
    hi = NCHUNKS - 1 - LANE * (lane - 1)
    return list(range(max(0, hi - LANE + 1), hi + 1))


def span(k):
    return BASE + k * CHUNK, min(BASE + (k + 1) * CHUNK, CAP)


def run(k, folder):
    receipt = folder / f"c{k:05d}.receipt"
    if receipt.exists():
        return k, "already done"
    s, e = span(k)
    src = folder / f"c{k:05d}.trawl"
    src.write_text(f"use a343507\n{M} {s} {e} search .\n", encoding="utf-8")
    part = folder / f"c{k:05d}.part"
    part.unlink(missing_ok=True)  # a half-written receipt from a stopped run would block the retry
    done = subprocess.run([sys.executable, "-m", "trawl", "fast", src.name, "--receipt", part.name], cwd=folder,
                          capture_output=True, text=True, encoding="utf-8")
    out = done.stdout.strip()
    if done.returncode != 0 or not out.isdigit() or not part.exists():
        return k, f"FAILED: {(done.stdout + done.stderr).strip()[-300:]}"
    part.replace(receipt)
    src.unlink()
    return k, "0 (nothing here)" if out == "0" else f"*** {out} *** a find! Say so in your pull request."


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lane", type=int)
    ap.add_argument("--workers", type=int, default=1, help="chunks at once (about one per core)")
    args = ap.parse_args()
    try:
        ks = chunks_of(args.lane)
    except ValueError as e:
        sys.exit(f"~ {e}")
    folder = ROOT / "advent" / "hunt" / f"lane{args.lane:03d}"
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "examples" / "a343507.trawl", folder / "a343507.trawl")
    lo, hi = span(ks[0])[0], span(ks[-1])[1]
    print(f"lane {args.lane}: chunks {ks[0]} to {ks[-1]}, k in ({lo:,}, {hi:,}], {args.workers} at a time")
    with ThreadPoolExecutor(max(1, args.workers)) as pool:
        for k, said in pool.map(lambda k: run(k, folder), ks):
            print(f"  chunk {k}: {said}", flush=True)


if __name__ == "__main__":
    main()
