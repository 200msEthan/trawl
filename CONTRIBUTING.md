# Contributing to Trawl

Thanks for wanting to help. Small, careful changes are the most welcome kind. Please be kind: see the [Code of Conduct](CODE_OF_CONDUCT.md).

## Your first PR in 10 minutes

Never opened a pull request before? This is the whole trip, start to finish.

1. **Pick an issue.** Open the [good first issues](https://github.com/connabyss/trawl/labels/good%20first%20issue)
   and choose one nobody has claimed. Comment "I'll take this" so nobody else starts it. We'll assign it to you.
   The example programs (happy numbers, Armstrong numbers, amicable pairs) are the gentlest start.
2. **Fork and clone.** Press **Fork** on GitHub, then:
   ```
   git clone https://github.com/YOUR-NAME/trawl && cd trawl
   git switch -c my-example
   pip install -e '.[test]'
   ```
3. **Make the change.** The issue says which files to touch and what "done" looks like. Try your program with
   `trawl run yours.trawl` and with `trawl fast yours.trawl` (which needs gcc or clang): both must print the same.
4. **Check it.** Changed the interpreter, an example or a library? First run `python playground/build.py` and
   commit `playground/index.html` too. Then `python -m pytest` should pass, and run `python -m pytest --all` once
   before you open the PR.
5. **Push and open the PR.**
   ```
   git add -A && git commit -m "feat(examples): Armstrong numbers"
   git push -u origin my-example
   ```
   GitHub prints a link to open the pull request. Write `Fixes #123` in it.
6. **What happens next.** CI runs on Linux, macOS and Windows, and a review bot (CodeRabbit) leaves comments
   within a few minutes. CodeRabbit is an AI reviewer: once you've fixed what it flagged, click **Resolve
   conversation** on that comment, or reply if you disagree. Not sure? Ask, and a maintainer will resolve it
   for you. A maintainer answers within a day, says in one note which of its points matter, and once
   it's green and the comments are handled, we squash-merge it. Your name goes in CONTRIBUTORS.md.

Stuck at any step? Say so on the issue. That's normal, and we'll help you finish.
Not sure how to write something in Trawl? Comment `/trawl` followed by your question, and the Trawl bot (a local model,
not a person, and it can be wrong) answers with a program it ran in real Trawl, plus what it printed.

## Ways to help

- **Engines that disagree.** A program where `trawl run` and `trawl fast` print different things is a bug. Open
  an issue with the program and both outputs.
- **Confusing errors.** A `~` message that doesn't say what went wrong in plain words.
- **Good first issues.** The ones labeled
  [good first issue](https://github.com/connabyss/trawl/labels/good%20first%20issue) say where to look.
- **New words or library pieces.** Please open an issue first, so we can talk before you build it.

## Set up

```
git clone https://github.com/connabyss/trawl && cd trawl
pip install -e .[test]
python -m pytest          # the quick run, about two minutes
python -m pytest --all    # everything, as CI runs it: a few minutes
```

Run `--all` before you open a pull request.

You need Python 3.10 or newer and gcc or clang (the native half of the tests compiles C).

## The rules that keep Trawl honest

- **The interpreter is the definition.** `trawl/interp.py` and [docs/SPEC.md](docs/SPEC.md) say
  what a program means. If `trawl fast` prints something different, the compiler has the bug.
- **Both engines, same output.** A new word goes into the interpreter, the compiler
  (`trawl/cgen.py` plus `trawl/runtime/`), the spec, and a test that runs it on both.
- **Old programs keep working.** Every program in `tests/programs/` must keep printing exactly
  its `.out` file. Don't edit the `.out` files to make a test pass.
- **A fix comes with a test that fails without it.**
- **Errors are part of the language.** Messages start with `~`, say what went wrong in plain
  words, and are the same in both engines.

## Where things are

| | |
|---|---|
| `trawl/lang.py` | reading a program: tokens, `use`, parsing, error messages |
| `trawl/interp.py` | the reference interpreter |
| `trawl/cgen.py` | the compiler to C |
| `trawl/runtime/` | the C runtime: numbers, big integers, seabed, echo, worlds |
| `trawl/lib/` | the standard library, written in Trawl |
| `tests/test_trawl.py` | the test suite |
| `tests/programs/` | old Tide programs and the exact output each must print |
| `docs/CONFORMANCE.md` | programs with the exact output each must print; `tests/test_conformance.py` runs them on both engines |
| `docs/grammar.ebnf` | the formal grammar |
| `playground/` | the browser playground. `playground/build.py` builds `index.html` from the interpreter |
| `tests/playground/` | browser tests for the playground |

## The playground

`playground/index.html` embeds the interpreter, the libraries and the examples. After you change any of them, run
`python playground/build.py` and commit `index.html` too. A test fails when it's out of date. Merging into
`main` publishes the playground.

Changed the page itself? Run its browser tests (once: `cd tests/playground && npm install && npx playwright install chromium`),
then `node tests/playground/state.test.js`.

## Pull requests

- One change per pull request. A short title in the [Conventional Commit](https://www.conventionalcommits.org/)
  style, like `fix(cgen): match the interpreter on negative modulo`.
- Say what was wrong, what you changed and how you checked it.
- CI runs `python -m pytest --all` on Linux, macOS and Windows, plus the playground checks. All must pass.
- AI helped? Welcome. Add an `Assisted-by: <tool>` line to the commit or the pull request, and make sure you've
  read and run the change yourself. Coding agents: read [AGENTS.md](AGENTS.md) too.
