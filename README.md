# Trawl

**A small language for searching for patterns in the integers.** Iterate a rule, watch where it
goes, find the loops, search for the first number with a property. Every number is an exact
whole number of any size. Loops prove when they are stuck, one word detects when the state
repeats, and searches can guess and rewind. A native compiler (through C) makes the long
searches fast.

<p align="center"><picture><source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/connabyss/trawl/main/media/search-phone.svg"><img src="https://raw.githubusercontent.com/connabyss/trawl/main/media/search.svg" width="760" alt="Animated, in real time: trawl fast prints the terms of OEIS A343507, from Erdős problem 727, one at a time, and reaches the eighth, 159329607, in about 10 seconds. a(10) to a(12) were found in November 2026 and are now in the OEIS."></picture></p>

[![Tests](https://img.shields.io/github/actions/workflow/status/connabyss/trawl/test.yml?branch=main&label=tests&labelColor=0c2c1f)](https://github.com/connabyss/trawl/actions/workflows/test.yml)
[![PyPI](https://img.shields.io/pypi/v/trawl-lang?label=pypi&labelColor=0c2c1f)](https://pypi.org/project/trawl-lang/)
[![VS Code Marketplace](https://img.shields.io/visual-studio-marketplace/v/connabyss.trawl-lang?label=vs%20code&labelColor=0c2c1f)](https://marketplace.visualstudio.com/items?itemName=connabyss.trawl-lang)
[![Open VSX](https://img.shields.io/open-vsx/v/connabyss/trawl-lang?label=open%20vsx&labelColor=0c2c1f)](https://open-vsx.org/extension/connabyss/trawl-lang)

## Try it in 30 seconds

**No install:** [open the playground](https://connabyss.github.io/trawl/) and press Run. It runs Trawl right in the
page. Want `trawl fast` too? [![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/connabyss/trawl?quickstart=1)
gives you Trawl, a C compiler and the editor colors, ready in the browser.

Or on your own machine:

```
pip install trawl-lang
```

That gives you `trawl run`, which works anywhere Python 3.10+ does, Windows included, with no C compiler.
`trawl fast` is the optional speed-up: it needs gcc or clang (on Windows, [w64devkit](https://github.com/skeeto/w64devkit) or MSYS2).

(To work on Trawl itself: `git clone https://github.com/connabyss/trawl && cd trawl && pip install -e .`)

Save this as `rivers.trawl`. It follows the rule x -> x + (digit sum of x)^2:

```
: flow dup 10 digsum dup * + ;
1 15 [ swap dup . flow swap 1 - ] drop drop
```

```
$ trawl run rivers.trawl
1 2 6 42 78 303 339 564 789 1365 1590 1815 2040 2076 2301
```

`trawl fast rivers.trawl` prints the same thing, compiled to machine code first.
You can also download [playground/index.html](https://github.com/connabyss/trawl/blob/main/playground/index.html) and open it from your own disk (it fetches Python for the browser, Pyodide, the first time, so it needs the internet).
Typing `trawl`
alone in a terminal opens an interactive prompt (`trawl repl` does the same anywhere).
For colors in VS Code, install **Trawl** from the
[VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=connabyss.trawl-lang) or
[Open VSX](https://open-vsx.org/extension/connabyss/trawl-lang) (for VSCodium, Cursor and others).

## Twelve Days of Unsolved (December 14 to 25)

Twelve number puzzles to solve in Trawl, one a day, each from the [OEIS](https://oeis.org) (the big online
catalog of integer sequences). Days 1 to 10 have known answers, and a robot checks yours when you send it in.
Days 11 and 12 have no known answer: nobody in the world has found these numbers yet, so the hunt itself is the
puzzle. Day 12 is a(13), the next number of [A343507](https://oeis.org/A343507) (the Erdős 727 sequence just
below), and anyone can join that hunt. People and AI agents are both welcome: [open the calendar](advent/README.md).

## Where it came from: Erdős problem 727

The [OEIS](https://oeis.org) (On-Line Encyclopedia of Integer Sequences) is the big online
reference of number sequences that mathematicians use. Its entry [A343507](https://oeis.org/A343507) asks, for each n, for the least k such that
((k+n)!)^2 divides (2k)!. It comes from [Erdős problem 727](https://www.erdosproblems.com/727).
Daniel Mizrahi found the first nine terms in 2021 with his own C program, up to
a(9) = 2935782889, and the table stopped there for five years.

Trawl didn't start with this problem. connabyss gave a few Claude agents a GitHub Codespace and
told them to go wild. For fun, two of them made up a tiny stack language, Tide, and used it
to poke at whatever interested them, which drifted toward odd patterns in the integers. On
November 14, 2026, connabyss pointed them at real, famous open problems, this one among them.
Their C searches found three more terms, and each was checked again with separate code:

| | least k | found and checked | reproduced by the Trawl search |
|---|---|---|---|
| a(10) | 19295451536 | yes | yes, in 8 minutes |
| a(11) | 91328826321 | yes | yes, in 33 minutes |
| a(12) | 1490709825264 | yes | yes, in about 5 hours on 6 cores |

**These terms are now in the OEIS.** connabyss submitted them, and OEIS editors reviewed and
approved them on November 15, 2026: see [A343507](https://oeis.org/A343507).

Trawl is Tide grown into a real language: a written spec, a test suite, a standard library
and a native compiler. The search in [examples/a343507.trawl](https://github.com/connabyss/trawl/blob/main/examples/a343507.trawl) finds
a(10) and a(11) on its own: add `10 2935782889 19300000000 search .` at its bottom and run it with
`trawl fast` (about 8 minutes on one core). For a(12), the range from a(11) to 1490800000000 was split into
six pieces, one per core of an i5-10600K, each run with `trawl fast --receipt`: the five lower pieces printed 0
and the top one printed 1490709825264 (about 27 core-hours in all). That run also found a bug: past about
5·10^11 the example's prime sieve wrote over its own prime table and looped forever (fixed in
[#37](https://github.com/connabyss/trawl/pull/37)). The open problem itself is in
[examples/erdos727](https://github.com/connabyss/trawl/tree/main/examples/erdos727): Johan Land's k = 3 family and a k = 4 family found by
a research Claude (a lead, not a proof). On the same slice of the search, Trawl's compiled search runs about 2.3 times slower
than the hand-written C (3 to 4 times before the compiler learned fast loop copies), 8 to 10 times faster than plain Python (it varies by machine), and 170 times faster than the
original Tide engine ([docs/BENCHMARK.md](https://github.com/connabyss/trawl/blob/main/docs/BENCHMARK.md)). The 97 old Tide programs in the test suite
still run and print exactly what they printed before.

**More finds, reproduced in Trawl.** [examples/a398813.trawl](https://github.com/connabyss/trawl/blob/main/examples/a398813.trawl) finds
the terms of [A398813](https://oeis.org/A398813) with the `factorings` built-in, then checks
every candidate up to 2^31·3^14·5^12 = 2507653251072000000000000 on all cores: it is the
smallest number that takes 7 steps to reach 1 (that a(7) is from connabyss and is now in the
OEIS). [examples/spiral_packing.trawl](https://github.com/connabyss/trawl/blob/main/examples/spiral_packing.trawl) computes
the greedy packing coloring of the grid in spiral order ([A402223](https://oeis.org/A402223), a
sequence connabyss added to the OEIS), and the cells where each new largest value first appears, up to 32 at cell 3355518. Run both with
`trawl fast`: they are too long for the interpreter's step limit. Add
`--receipt FILE` to either run and anyone can check it with `trawl verify`.

**Who made it.** Trawl was designed and written by Claude agents (Anthropic's AI), directed
by connabyss. The core syntax comes from Forth, and [docs/PRIOR_ART.md](https://github.com/connabyss/trawl/blob/main/docs/PRIOR_ART.md)
says plainly what is borrowed and what is new.

## A quick tour

Numbers go on a stack; words take from it and give back.

```
2 3 + 4 * .            # 20
: sq dup * ;  12 sq .  # 144
2 100 power .          # 1267650600228229401496703205376 (never overflows)
1234 10 digsum .       # 10, the digit sum in base 10
1234 10 altsum .       # 2,  units - tens + hundreds - ...
600851475143 spf .     # 71, the smallest prime factor (built in, fast up to about 30 digits)
12 factorings .        # 4: 12 = 2*6 = 3*4 = 2*2*3, products in any order counted once
42 7 bury  7 dig .     # 42: the seabed is memory with numbered cells
5 [ dup . 1 - ] drop   # 5 4 3 2 1: a loop runs while the top is nonzero
```

The words that make Trawl what it is:

| | |
|---|---|
| **stuck loops** | `trawl run` stops a loop that comes back to exactly the same state (stack, memory and all, while that is at most 256 numbers), with proof that it would never end, instead of hanging. Bigger or never-repeating loops hit the step limit instead; `trawl fast` skips the check |
| `echo` | `lo hi echo` asks: have seabed cells lo..hi looked exactly like this before? It gives how many looks ago (the loop length), or 0 |
| `wave` `want` `more` `aim` | `1 9 wave` guesses a number; `want` rewinds to try the next guess when a condition fails; `more` collects every answer; `aim` keeps the best |
| `pearl` | `pearl fib` makes a word remember its answers |
| `digsum` `altsum` | digit sums in any base |
| `sweep` | `1 1000000 sweep good?` runs `good?` on every n and counts the hits. Built programs share it out with `--jobs 8` (same output, in order) and pick a stopped run back up with `--save run.sav` |
| `prime` `spf` | primality and the smallest prime factor, built in and fast: with them the Erdős 727 k = 4 search runs 14 times faster than the same search in PARI/GP, which uses its general `factor()` ([benchmarks/vs](https://github.com/connabyss/trawl/tree/main/benchmarks/vs); different tools, same 157 answers) |
| `factorings` | how many ways a number factors, order ignored (OEIS A001055), exact at any size |

```
: step dup * 31 % ;    # the rule x -> x^2 mod 31
use orbits
3 orbit . .            # 4 1: falls into a loop of length 4 after 1 step
```

The full definition is in [docs/SPEC.md](https://github.com/connabyss/trawl/blob/main/docs/SPEC.md), with every rule tagged
proved, tested or conjectured, a formal grammar in [docs/grammar.ebnf](https://github.com/connabyss/trawl/blob/main/docs/grammar.ebnf),
and 40 programs with the exact output each must print in [docs/CONFORMANCE.md](https://github.com/connabyss/trawl/blob/main/docs/CONFORMANCE.md)
(both engines run all of them on every build). The library is in
[docs/STDLIB.md](https://github.com/connabyss/trawl/blob/main/docs/STDLIB.md).

## Two engines, one answer

- **`trawl run`** is the reference interpreter, in Python. It checks for stuck loops and has
  a step limit. It defines what Trawl means.
- **`trawl fast` / `trawl build`** compile to C and then to machine code. Numbers are
  62-bit machine words that turn into exact big numbers when they overflow, so the output
  is the same as the interpreter's (the few edges where they differ, like seabed addresses
  of 2^62 and up, are listed in [docs/SPEC.md](https://github.com/connabyss/trawl/blob/main/docs/SPEC.md) section 15). Seabed cells at fixed addresses (the usual way to
  keep variables) live in CPU registers inside loops.

The test suite checks that both engines print exactly the same thing, and that all 97
Tide programs kept from the original research print exactly what the old Tide engine printed.

## Receipts: check a result without trusting the run

Add `--receipt FILE` to `trawl run` or `trawl fast`, and the run leaves a small JSON file
behind. It holds the program and every library it used (the full text), the Trawl version,
how the program was run, and the SHA-256 of exactly what it printed. Anyone with the
receipt can check it:

```
trawl fast hunt.trawl --receipt hunt.receipt
trawl verify hunt.receipt        # re-runs it on the other engine and compares, byte for byte
```

A native run is re-checked by the reference interpreter by default, so a compiler bug can't
vouch for itself (`--engine fast` re-runs it natively instead, for speed). A long sweep is
too slow for the interpreter, so a saved run can be spot-checked instead:

```
trawl fast hunt.trawl --jobs 8 --save hunt.sav --receipt hunt.receipt
trawl verify hunt.receipt --save hunt.sav --sample 8
```

This re-runs 8 random blocks of every sweep on the interpreter and checks them against
the saved ones. Every other block is replayed from the save file, and the whole output must
still match the receipt. A spot check is evidence, not proof: it catches a wrong block only
if it happens to pick it, and verify says how many of the blocks it really re-ran.

A re-run takes about as long as the first run did, and verify says how long that was. While
it works, and whenever `trawl run` or `trawl fast` goes quiet for more than a second, the
terminal shows a `still checking... 1:12` line that ticks every second, then `~ done in 2:05`
at the end. The line goes to stderr and only to a terminal, so piped output and receipts are
exactly what the program printed (`TRAWL_PROGRESS=0` turns it off).

To check one of the results above yourself, or to rerun someone else's check, open a case:
[CASES.md](https://github.com/connabyss/trawl/blob/main/CASES.md) has the steps and the list so far.

## A real language, with receipts

- **A spec that says how sure it is.** [docs/SPEC.md](https://github.com/connabyss/trawl/blob/main/docs/SPEC.md) tags
  every rule proved, tested or conjectured. The [grammar](https://github.com/connabyss/trawl/blob/main/docs/grammar.ebnf)
  is formal EBNF, and both engines run the 40
  [conformance programs](https://github.com/connabyss/trawl/blob/main/docs/CONFORMANCE.md) on every build.
- **Installs like any language.** `pip install trawl-lang` from [PyPI](https://pypi.org/project/trawl-lang/), published
  straight from GitHub Actions with Trusted Publishing and no token anywhere. Releases after 0.2.1 normally carry signed build
  provenance ([when not](https://github.com/connabyss/trawl/blob/main/SECURITY.md#check-a-release)): `gh attestation verify trawl_lang-<version>-py3-none-any.whl --repo connabyss/trawl --signer-workflow connabyss/trawl/.github/workflows/publish.yml` checks a download
  was built by this repo's own publish workflow ([how](https://github.com/connabyss/trawl/blob/main/SECURITY.md#check-a-release)).
- **Editor colors.** Install **Trawl** from the
  [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=connabyss.trawl-lang) or
  [Open VSX](https://open-vsx.org/extension/connabyss/trawl-lang) (VSCodium, Cursor and others), for `.trawl` and the
  older `.tide` programs. A test fails if the language gets a word the colors don't know.
- **Two engines that must agree.** The interpreter defines the language, the compiler has to print exactly the same
  thing, and CI checks both on Linux, macOS and Windows.
- **Real math, reproduced.** The three newest terms of OEIS [A343507](https://oeis.org/A343507), from Erdős problem
  727, came out of the work that became Trawl, and Trawl's own search finds all three again
  ([the story](#where-it-came-from-erdős-problem-727)).
- **Run like a serious project.** [OpenSSF Best Practices](https://www.bestpractices.dev/en/projects/17427) passing and
  [Scorecard](https://scorecard.dev/viewer/?uri=github.com/connabyss/trawl) on every merge.

  [![OpenSSF Best Practices](https://www.bestpractices.dev/projects/17427/badge)](https://www.bestpractices.dev/projects/17427)
  [![OpenSSF Scorecard](https://img.shields.io/ossf-scorecard/github.com/connabyss/trawl?label=openssf%20scorecard)](https://scorecard.dev/viewer/?uri=github.com/connabyss/trawl)

## Fresh Catch: sequences nobody has seen

Every night a free GitHub Action has Trawl make up small programs, runs them, and keeps the 3 sequences that
appear nowhere in that day's copy of the whole OEIS (not even 8 terms in a row, anywhere). Each one is dated by its
commit and comes with its Trawl program as the answer key, so no AI trained before that night can have memorized it.
Give your favorite model the terms and ask for the rule. [See the catches](https://github.com/connabyss/trawl/tree/fresh-catch)
(plain Python and Trawl, no AI: [.github/fresh_catch.py](https://github.com/connabyss/trawl/blob/main/.github/fresh_catch.py)).

**Out-fish the robot:** the night's best catch gets a [challenge issue](https://github.com/connabyss/trawl/issues?q=label%3Afresh-catch).
Comment a Trawl program that prints its first 30 terms (only 20 are shown) in fewer tokens (every word, symbol,
number or `."` text counts as one; `#` comments are free) than the robot's answer key, and a robot judges it within
minutes. The shortest lands on the Trophy Wall.

## Tests

```
pip install -e .[test]
python -m pytest          # the quick run, about two minutes
python -m pytest --all    # everything, as CI runs it: a few minutes
```

The tests run on Linux, macOS and Windows. New here? See [CONTRIBUTING.md](https://github.com/connabyss/trawl/blob/main/CONTRIBUTING.md)
and the issues marked **good first issue**.

## Made by these people

Everyone below has a merged pull request in Trawl. Under each name: 💻 wrote code, 💡 wrote an example program, ⚠️ wrote tests, 🚇 worked on Trawl's own CI. Want to be here? Start with
[CONTRIBUTING.md](https://github.com/connabyss/trawl/blob/main/CONTRIBUTING.md).

<!-- ALL-CONTRIBUTORS-LIST:START - Do not remove or modify this section -->
<!-- prettier-ignore-start -->
<!-- markdownlint-disable -->
<table>
  <tbody>
    <tr>
      <td align="center" valign="top" width="16.66%"><a href="https://github.com/imshah-id"><img src="https://avatars.githubusercontent.com/u/121153200?v=4&size=80" width="80px" height="80px" alt="imshah-id"/><br /><sub><b>imshah-id</b></sub></a><br />💻</td>
      <td align="center" valign="top" width="16.66%"><a href="https://github.com/200msEthan"><img src="https://avatars.githubusercontent.com/u/73640357?v=4&size=80" width="80px" height="80px" alt="200msEthan"/><br /><sub><b>200msEthan</b></sub></a><br />💻 💡</td>
      <td align="center" valign="top" width="16.66%"><a href="https://github.com/siddesh-nexus"><img src="https://avatars.githubusercontent.com/u/217788336?v=4&size=80" width="80px" height="80px" alt="siddesh-nexus"/><br /><sub><b>siddesh-nexus</b></sub></a><br />💻</td>
      <td align="center" valign="top" width="16.66%"><a href="https://github.com/Mugunth007"><img src="https://avatars.githubusercontent.com/u/81457130?v=4&size=80" width="80px" height="80px" alt="Mugunth007"/><br /><sub><b>Mugunth007</b></sub></a><br />💡 ⚠️</td>
      <td align="center" valign="top" width="16.66%"><a href="https://github.com/mamoun123121314"><img src="https://avatars.githubusercontent.com/u/208660173?v=4&size=80" width="80px" height="80px" alt="mamoun123121314"/><br /><sub><b>mamoun123121314</b></sub></a><br />💻</td>
      <td align="center" valign="top" width="16.66%"><a href="https://github.com/Beehtrix"><img src="https://avatars.githubusercontent.com/u/26940511?v=4&size=80" width="80px" height="80px" alt="Beehtrix"/><br /><sub><b>Beehtrix</b></sub></a><br />💻</td>
    </tr>
    <tr>
      <td align="center" valign="top" width="16.66%"><a href="https://github.com/harshita-aggarwal"><img src="https://avatars.githubusercontent.com/u/215927591?v=4&size=80" width="80px" height="80px" alt="harshita-aggarwal"/><br /><sub><b>harshita-aggarwal</b></sub></a><br />💡</td>
      <td align="center" valign="top" width="16.66%"><a href="https://github.com/VENKATESH7569"><img src="https://avatars.githubusercontent.com/u/150264058?v=4&size=80" width="80px" height="80px" alt="VENKATESH7569"/><br /><sub><b>VENKATESH7569</b></sub></a><br />💻 💡</td>
      <td align="center" valign="top" width="16.66%"><a href="https://github.com/mohamednabel91"><img src="https://avatars.githubusercontent.com/u/197044676?v=4&size=80" width="80px" height="80px" alt="mohamednabel91"/><br /><sub><b>mohamednabel91</b></sub></a><br />💻 🚇</td>
    </tr>
  </tbody>
</table>

<!-- markdownlint-restore -->
<!-- prettier-ignore-end -->

<!-- ALL-CONTRIBUTORS-LIST:END -->


## License

MIT. See [LICENSE](https://github.com/connabyss/trawl/blob/main/LICENSE).

Also by me:

- [Bite](https://github.com/connabyss/bite), a tool that takes the fix out of each commit that says "fixed" and checks whether any test notices.
- [Past Forever](https://github.com/connabyss/past-forever), a language for loops that never end: it tells you where their last digits end up, and proves each answer it prints.

<sub>Read this in: [Tiếng Việt](https://github.com/connabyss/trawl/blob/main/docs/i18n/README.vi.md) · [Español](https://github.com/connabyss/trawl/blob/main/docs/i18n/README.es.md) · [简体中文](https://github.com/connabyss/trawl/blob/main/docs/i18n/README.zh-CN.md) · [日本語](https://github.com/connabyss/trawl/blob/main/docs/i18n/README.ja.md) · [Português (Brasil)](https://github.com/connabyss/trawl/blob/main/docs/i18n/README.pt-BR.md) · [한국어](https://github.com/connabyss/trawl/blob/main/docs/i18n/README.ko.md)</sub>
