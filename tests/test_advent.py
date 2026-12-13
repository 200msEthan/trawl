"""Twelve Days of Unsolved (advent/): every turned-in program finds its day's answer. Running them needs a C compiler
(`trawl fast`), so that part is --all only. The quick tests check the calendar itself and the answer check."""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
ADVENT = ROOT / "advent"
SOLUTIONS = sorted((ADVENT / "solutions").glob("day*/*.trawl"))


def _check():
    """Advent's checker under its own name: rosetta/check.py is also called check, and sys.modules keeps only one."""
    if "advent_check" not in sys.modules:
        spec = importlib.util.spec_from_file_location("advent_check", ADVENT / "check.py")
        module = importlib.util.module_from_spec(spec)
        sys.modules["advent_check"] = module
        spec.loader.exec_module(module)
    return sys.modules["advent_check"]


@pytest.mark.slow
@pytest.mark.parametrize("path", SOLUTIONS, ids=[f"{p.parent.name}/{p.name}" for p in SOLUTIONS])
def test_turned_in_program_finds_the_answer(path):
    check = _check()
    day = check.day_of(path)
    output = "" if day in check.OPEN_DAYS else check.run(path, "fast")
    ok, message = check.verdict(day, path.read_text(encoding="utf-8"), output, check.answers())
    assert ok, message


def test_twelve_days_and_ten_answers():
    for day in range(1, 13):
        page = ADVENT / f"day{day:02}.md"
        assert page.exists(), page
        assert f"](day{day:02}.md)" in (ADVENT / "README.md").read_text(encoding="utf-8"), f"day {day} not in the table"
    known = json.loads((ADVENT / "answers.json").read_text(encoding="utf-8"))
    assert sorted(map(int, known)) == list(range(1, 11))


def test_right_answer_passes_and_wrong_one_fails():
    check = _check()
    known = {1: check.fingerprint(1, 42)}
    assert check.verdict(1, "6 7 * .", "42 \n", known)[0]
    assert not check.verdict(1, "6 8 * .", "48 \n", known)[0]


def test_typed_in_answer_fails_but_a_comment_is_fine():
    check = _check()
    known = {1: check.fingerprint(1, 42)}
    ok, message = check.verdict(1, "4_2 .", "42", known)
    assert not ok and "typed" in message
    assert check.verdict(1, "# the answer is 42\n6 7 * .", "42", known)[0]


def test_open_days_go_to_a_person():
    check = _check()
    ok, message = check.verdict(12, "1 .", "", {})
    assert ok and "by hand" in message


def test_folder_must_name_the_day():
    check = _check()
    assert check.day_of(Path("advent/solutions/day07/someone.trawl")) == 7
    with pytest.raises(ValueError):
        check.day_of(Path("advent/solutions/someone.trawl"))


def test_lanes_cover_the_hunt_window_exactly_once():
    sys.path.insert(0, str(ADVENT))
    try:
        import lane
    finally:
        sys.path.pop(0)
    seen = [k for n in range(1, lane.LANES + 1) for k in lane.chunks_of(n)]
    assert sorted(seen) == list(range(lane.NCHUNKS))
    assert lane.chunks_of(1)[-1] == lane.NCHUNKS - 1 and lane.span(lane.NCHUNKS - 1)[1] == lane.CAP
    assert lane.span(0)[0] == lane.BASE == 1490709825264
    with pytest.raises(ValueError):
        lane.chunks_of(lane.LANES + 1)


def test_advent_and_rosetta_checkers_load_side_by_side():
    sys.path.insert(0, str(ROOT / "rosetta"))
    try:
        import check as rosetta_check
    finally:
        sys.path.pop(0)
    advent = _check()
    assert advent is not rosetta_check
    assert hasattr(advent, "fingerprint") and hasattr(rosetta_check, "engine")
    assert Path(advent.__file__).resolve() == ADVENT / "check.py"


def test_digits_inside_a_word_name_are_not_a_typed_in_answer():
    check = _check()
    known = {1: check.fingerprint(1, 42)}
    assert check.verdict(1, ": a42 6 7 * ; a42 .", "42", known)[0]
    assert check.verdict(1, ": solve-42 6 7 * ; solve-42 .", "42", known)[0]
    assert not check.verdict(1, '."\n42"', "42", known)[0]  # printed text over two lines is still typed in
    assert not check.verdict(1, '." 42"', "42", known)[0]


def test_a_program_that_never_ends_is_stopped(tmp_path):
    check = _check()
    forever = tmp_path / "day01" / "forever.trawl"
    forever.parent.mkdir()
    forever.write_text("0 1 [ drop 1 + 1 ]\n", encoding="utf-8")
    with pytest.raises(subprocess.TimeoutExpired):
        check.run(forever, "run", timeout=3)


def test_a_stale_part_file_does_not_block_a_lane_retry(tmp_path, monkeypatch):
    sys.path.insert(0, str(ADVENT))
    try:
        import lane
    finally:
        sys.path.pop(0)
    stale = tmp_path / "c00000.part"
    stale.write_text('{"half', encoding="utf-8")
    seen = {}

    def fake_run(cmd, cwd, **kw):
        seen["part_there"] = stale.exists()
        return subprocess.CompletedProcess(cmd, 1, "", "stopped")

    monkeypatch.setattr(lane.subprocess, "run", fake_run)
    lane.run(0, tmp_path)
    assert seen == {"part_there": False}


def test_command_line_finds_a_relative_path_from_any_folder(tmp_path, monkeypatch, capsys):
    check = _check()
    program = tmp_path / "day01" / "someone.trawl"
    program.parent.mkdir()
    monkeypatch.setattr(check, "answers", lambda: {1: check.fingerprint(1, 42)})
    monkeypatch.chdir(tmp_path)
    for source, code in [("6 7 * .\n", 0), ("6 8 * .\n", 1)]:
        program.write_text(source, encoding="utf-8")
        monkeypatch.setattr(sys, "argv", ["check.py", "--run", "day01/someone.trawl"])
        with pytest.raises(SystemExit) as stop:
            check.main()
        assert stop.value.code == code, capsys.readouterr()


def test_a_program_that_prints_forever_is_stopped(tmp_path):
    check = _check()
    noisy = tmp_path / "day01" / "noisy.trawl"
    noisy.parent.mkdir()
    noisy.write_text("0 1 [ drop 1 + dup . 1 ]\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="more than 2000 bytes"):
        check.run(noisy, "run", timeout=60, max_output=2000)


def test_a_short_program_over_the_output_cap_is_stopped_too(tmp_path, monkeypatch):
    check = _check()
    real = subprocess.Popen

    class EndsBeforeTheFirstLook(real):  # the program finishes before the size is ever looked at in the loop
        def poll(self):
            self.wait()
            return super().poll()

    monkeypatch.setattr(check.subprocess, "Popen", EndsBeforeTheFirstLook)
    short = tmp_path / "day01" / "short.trawl"
    short.parent.mkdir()
    short.write_text("6 7 * . 8 .\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="more than 2 bytes"):
        check.run(short, "run", timeout=60, max_output=2)
