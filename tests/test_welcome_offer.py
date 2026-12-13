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
  *"is:open"*) echo "${FAKE_BUSY:-0}" ;;
  *"--jq .state"*) echo "${FAKE_STATE:-closed}" ;;
  *"/commits"*) printf '%s' "$FAKE_COMMITS" ;;
  *"art.json"*) printf '%s' "$FAKE_ART" ;;
  *"/files"*) echo "src/x.py" ;;
  *"pulls/7 --jq"*) printf '' ;;
  *"labels=good%20first%20issue"*) printf '%s' "$FAKE_OPEN" ;;
  *"labels=help%20wanted"*) printf '%s' "$FAKE_HELP" ;;
  *"pulls?state=open"*) [ "$FAKE_PRS" = FAIL ] && exit 1
    # one line per page: without --paginate only the first page comes back
    if [[ $* == *--paginate* ]]; then printf '%s' "$FAKE_PRS"; else printf '%s' "$FAKE_PRS" | head -n 1; fi ;;
  *"in:title Revert"*) printf '%s' "$FAKE_REVERTS" ;;
  *"merged:<"*"page="*) printf '%s' "$FAKE_MINE" ;;
  *"is:merged merged:<"*) echo "${FAKE_BEFORE:-2}" ;;
  *"is:pull-request is:merged"*) echo "" ;;
  *"is:issue"*) echo 0 ;;
esac
'''

ISSUES = "415\tAdd the README in Indonesian\thttps://x/415\n31\tTidy the README badges\thttps://x/31\n"


def thank(prs, issues=ISSUES, title="fix: a thing", regular_at="99", help_issues="", closes="", check=True, merged="2026-12-02T01:00:00Z", **fake):
    with tempfile.TemporaryDirectory() as tmp:
        gh = Path(tmp) / "gh"
        gh.write_text(FAKE_GH, encoding="utf-8")
        gh.chmod(gh.stat().st_mode | stat.S_IEXEC)
        env = dict(os.environ, PATH=f"{tmp}{os.pathsep}{os.environ['PATH']}", REPO="connabyss/x", NAME="X",
                   OWNER_LOGIN="connabyss", EASY="E", RELEASE_NOTE="", PLAYGROUND="", PLAY_URL="", TREE="T",
                   FAKE_OPEN=issues, FAKE_PRS=prs, TITLE=title, REGULAR_AT=regular_at, FAKE_HELP=help_issues,
                   CLOSES=closes, MERGED=merged, **{"FAKE_" + k.upper(): v for k, v in fake.items()})
        script = FN + 'thanks_mark="<!-- welcome:merged -->"\nthank_you 7 amy "$MERGED" "$TITLE" "$CLOSES"\n'
        done = subprocess.run(["bash", "-c", script], env=env, check=check, capture_output=True, text=True)
        return done.stdout if check else done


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



def test_every_claim_is_checked_before_it_is_said():
    # CH 12-13: the thank-you only says what it has checked is true (same checks as bite's welcome.yml)
    if sys.platform == "win32" or not shutil.which("bash"):
        import pytest
        pytest.skip("the workflow step is bash")  # reported as skipped, never as a pass
    issues = "31\tTidy the README badges\thttps://x/31\n"
    # one at a time: an issue assigned or a PR open (or a count that can't be read) means no new offer
    assert "x/31" in thank("", issues)
    for busy in ("1", "HTTP 502"):
        out = thank("", issues, busy=busy)
        assert "Want another?" not in out and "good first issues" not in out, out
    # "Closes" only for an issue that really closed
    assert "Closes #52." in thank("", issues, closes="52")
    assert "Closes" not in thank("", issues, closes="52", state="open")
    # co-authors are thanked too, never bots, Claude or the owner
    import json
    line = lambda a, m: json.dumps({"a": a, "m": m}) + "\n"
    commits = (line("amy", "fix\n\nCo-authored-by: Cy <123+cyd@users.noreply.github.com>\n"
                           "Co-authored-by: Claude <noreply@anthropic.com>")
               + line("dependabot[bot]", "bump") + line("connabyss", "tidy"))
    assert "Thanks @amy and @cyd." in thank("", issues, commits=commits)
    # message text is the contributor's words, not an account: only GitHub's author field and whole trailer lines count
    fake = line("amy", "fix\n@@author mallory\nsee Co-authored-by: x <zed@users.noreply.github.com> here")
    assert "Thanks @amy." in thank("", issues, commits=fake)
    # a revert takes off only the one merge it names, even when two share a title
    here = "https://api.github.com/repos/connabyss/x"
    mine = f"{here}\t3\tdocs: typo\n{here}\t4\tdocs: typo\n"
    one = thank("", issues, before="4", mine=mine, reverts=f'{here}\tRevert "docs: typo"\tReverts connabyss/x#4\n')
    two = thank("", issues, before="4", mine=mine, reverts=f'{here}\tRevert "docs: typo"\t\n')
    assert one.startswith("Merged, your 4th across these repos."), one
    assert two.startswith("Merged. Five here"), two  # a hand-made revert that fits both can't say which


def test_the_art_line_only_once_the_gift_is_really_painted():
    if sys.platform == "win32" or not shutil.which("bash"):
        import pytest
        pytest.skip("the workflow step is bash")  # reported as skipped, never as a pass
    # amy's 1st merge here would earn the art line: only said once art.json names the PR
    import datetime as dt
    first = dict(before="0")
    out = thank("", art='"https://github.com/connabyss/x/pull/7"', **first)
    assert "connabyss.github.io/room/" in out, out
    out = thank("", art="", **first)  # merged long ago and never painted: thank them without it
    assert "room/" not in out and "profile art" not in out, out
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    done = thank("", art="", merged=now, check=False, **first)  # just merged: wait for the next run
    assert done.returncode != 0 and "<!-- welcome:merged -->" not in done.stdout


if __name__ == "__main__":
    test_a_starter_an_open_pull_request_already_fixes_is_not_offered()
    test_sharing_only_the_projects_name_is_not_close_and_short_readme_offers_are_skipped()
    test_a_regular_is_never_offered_a_beginner_issue()
    test_every_claim_is_checked_before_it_is_said()
    test_the_art_line_only_once_the_gift_is_really_painted()
    print("ok: welcome offer check")


def test_a_revert_keeps_only_the_line_that_names_its_pr():
    # CodeRabbit on PF 208: whole revert bodies in one environment variable can pass Linux's 128 KiB limit, and
    # then nothing is taken off. The workflow's own jq keeps only "Reverts owner/repo#N" from each body.
    import json, re, shutil, subprocess
    if not shutil.which("jq"):
        import pytest
        pytest.skip("needs jq")
    jq = re.search(r"in:title Revert\" '([^']*)'", FLOW).group(1)
    page = {"items": [{"repository_url": "u", "title": 'Revert "x"', "body": "Reverts connabyss/bite#3\n\n" + "y" * 200000},
                      {"repository_url": "u", "title": "t", "body": None}]}
    out = subprocess.run(["jq", "-r", jq], input=json.dumps(page), capture_output=True, text=True, check=True).stdout
    assert out == 'u\tRevert "x"\tReverts connabyss/bite#3\nu\tt\t\n'
