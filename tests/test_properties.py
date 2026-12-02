"""Property tests (Hypothesis makes up the numbers): the interpreter's arithmetic and digit words must agree with
Python's own big integers and with the facts docs/SPEC.md promises, for any size and sign."""
import pytest

pytest.importorskip("hypothesis")  # in .[test]
from hypothesis import given, settings, strategies as st  # noqa: E402

from trawl.interp import run_source  # noqa: E402

BIG = st.integers(min_value=-10**40, max_value=10**40)


def out(src):
    return run_source(src)[0].split()


@settings(max_examples=200, deadline=None)
@given(BIG, BIG)
def test_arithmetic_matches_python(a, b):
    expect = [a + b, a - b, a * b, int(a < b), int(a == b)]
    if b:
        expect += [a // b, a % b]
    ops = ["+", "-", "*", "<", "="] + (["/", "%"] if b else [])
    assert out(" ".join(f"{a} {b} {op} ." for op in ops)) == [str(x) for x in expect]


@settings(max_examples=200, deadline=None)
@given(BIG, st.integers(min_value=2, max_value=36))
def test_digit_sums_keep_the_promised_remainders(x, base):
    s, t = map(int, out(f"{x} {base} digsum . {x} {base} altsum ."))
    assert s % (base - 1) == abs(x) % (base - 1)
    assert t % (base + 1) == abs(x) % (base + 1)
