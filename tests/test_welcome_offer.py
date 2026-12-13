"""Offline check for the merge thank-you's "Want another?" offer: a fake `gh`, no network. Runs under pytest or on
its own (python3 tests/<this file>). 12-11 (bite PR 417): the offer named an issue as "nobody has picked it up yet"
while an open pull request ("Fixes #415") was already fixing it. A claim can be a pull request, not only a comment
or an assignee, and when open pull requests can't be read, no starter is offered."""
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

FLOW = (Path(__file__).resolve().parent.parent / ".github" / "workflows" / "welcome.yml").read_text(encoding="utf-8")
THANKS = FLOW.split("          thank_you() {\n", 1)[1].split("\n          }\n", 1)[0]
FN = "thank_you() {\n" + textwrap.dedent(THANKS) + "\n}\n"

FAKE_GH = r'''#!/usr/bin/env bash
args="$*"
case "$args" in
  *"/files"*) echo "src/x.py" ;;
  *"pulls/7 --jq"*) printf '' ;;
  *"labels=good%20first%20issue"*) printf '%s' "$FAKE_OPEN" ;;
  *"labels=help%20wanted"*) printf '%s' "$FAKE_HELP" ;;
  *"pulls?state=open"*) [ "$FAKE_PRS" = FAIL ] && exit 1
    # one line per page: without --paginate only the first page comes back
    if [[ $* == *--paginate* ]]; then printf '%s' "$FAKE_PRS"; else printf '%s' "$FAKE_PRS" | head -n 1; fi ;;
  *"is:merged merged:<"*) echo 2 ;;
  *"is:pull-request is:merged"*) echo "" ;;
  *"is:issue"*) echo 0 ;;
esac
'''

ISSUES = "415\tAdd the README in Indonesian\thttps://x/415\n31\tTidy the README badges\thttps://x/31\n"


def thank(prs, issues=ISSUES, title="fix: a thing", regular_at="99", help_issues=""):
    with tempfile.TemporaryDirectory() as tmp:
        gh = Path(tmp) / "gh"
        gh.write_text(FAKE_GH, encoding="utf-8")
        gh.chmod(gh.stat().st_mode | stat.S_IEXEC)
        env = dict(os.environ, PATH=f"{tmp}{os.pathsep}{os.environ['PATH']}", REPO="connabyss/x", NAME="X",
                   OWNER_LOGIN="connabyss", EASY="E", RELEASE_NOTE="", PLAYGROUND="", PLAY_URL="", TREE="T",
                   FAKE_OPEN=issues, FAKE_PRS=prs, TITLE=title, REGULAR_AT=regular_at, FAKE_HELP=help_issues)
        script = FN + 'thanks_mark="<!-- welcome:merged -->"\nthank_you 7 amy 2026-12-02T01:00:00Z "$TITLE" ""\n'
        return subprocess.run(["bash", "-c", script], env=env, check=True, capture_output=True, text=True).stdout


def test_a_starter_an_open_pull_request_already_fixes_is_not_offered():
    if sys.platform == "win32" or not shutil.which("bash"):
        import pytest
        pytest.skip("the workflow step is bash")  # reported as skipped, never as a pass
    out = thank("docs: Indonesian README Fixes #415\n")
    assert "x/415" not in out and "[Tidy the README badges](https://x/31) is open" in out, out
    out = thank("something Fixes #4150\n")  # #4150 is not #415: only the whole number counts
    assert "x/415)" in out, out
    out = thank("docs: typo #9\ndocs: Indonesian README Fixes #415\n")  # a claim on a later page still counts
    assert "x/415" not in out and "[Tidy the README badges](https://x/31) is open" in out, out
    out = thank("Fixes #415 and #31\n")  # every starter taken: the plain list
    assert "x/415" not in out and "x/31" not in out and "[good first issues](E)" in out, out
    out = thank("FAIL")  # pull requests unreadable: offer none rather than one that may be taken
    assert "x/415" not in out and "x/31" not in out and "[good first issues](E)" in out, out


def test_sharing_only_the_projects_name_is_not_close_and_short_readme_offers_are_skipped():
    # 12-12 (bite, after a pre-commit hook merged): "Translate Bite's short README ... is close to what you've done
    # here" because both titles said the project's name. CH wants only full translations, so "short README" is skipped.
    if sys.platform == "win32" or not shutil.which("bash"):
        import pytest
        pytest.skip("the workflow step is bash")  # reported as skipped, never as a pass
    issues = ("253\tTranslate Trawl's short README into your language\thttps://x/253\n"
              "204\tTry a new trick on Past Forever and Trawl\thttps://x/204\n")
    out = thank("", issues, "feat: add Trawl and Past Forever live hook")
    assert "x/253" not in out and "close to what you've done" not in out, out
    assert "[Try a new trick on Past Forever and Trawl](https://x/204) is open, and nobody" in out, out



def test_a_regular_is_never_offered_a_beginner_issue():
    # CH 12-13 (bite PR 462): a five-time contributor was offered "Add the README in Turkish (docs, beginner)".
    # Someone with 3+ merges (amy's 3rd here) gets an open "help wanted" issue that isn't easy or beginner, or none.
    if sys.platform == "win32" or not shutil.which("bash"):
        import pytest
        pytest.skip("the workflow step is bash")  # reported as skipped, never as a pass
    assert 'REGULAR_AT: "3"' in FLOW
    easy = "418\tAdd the README in Turkish (docs, beginner)\thttps://x/418\tdocumentation,good first issue,difficulty: easy\n"
    help_ = (easy + "419\tFix the beginner guide\thttps://x/419\thelp wanted\n"
             + "420\tAdd examples for Beginners\thttps://x/420\thelp wanted\n"
             + "53\tPuzzle: write a quine\thttps://x/53\thelp wanted,difficulty: medium\n")
    out = thank("", easy, regular_at="3", help_issues=help_)
    assert "x/418" not in out and "x/419" not in out and "x/420" not in out and "eginner" not in out, out
    assert "[Puzzle: write a quine](https://x/53) is open" in out, out
    out = thank("", easy, regular_at="3", help_issues=easy)  # nothing fits: no offer, never the beginner list
    assert "Want another?" not in out and "good first issues" not in out, out
    out = thank("", easy, regular_at="4", help_issues=help_)  # not a regular yet: the starter, as before
    assert "[Add the README in Turkish (docs, beginner)](https://x/418)" in out, out


if __name__ == "__main__":
    test_a_starter_an_open_pull_request_already_fixes_is_not_offered()
    test_sharing_only_the_projects_name_is_not_close_and_short_readme_offers_are_skipped()
    test_a_regular_is_never_offered_a_beginner_issue()
    print("ok: welcome offer check")
