"""Offline check for the welcome workflow's merge thank-yous: a fake `gh`, no network. Runs under pytest or on
its own (python3 tests/<this file>). The sweep reads every pull request updated in the last 2 days, and an old
merged one shows up there too when someone comments on it or labels it. It must thank only fresh merges, or
a thank-you lands weeks late (or twice)."""
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

FLOW = (Path(__file__).resolve().parent.parent / ".github" / "workflows" / "welcome.yml").read_text(encoding="utf-8")
PR_SCRIPT = textwrap.dedent(FLOW.split("  pull-requests:\n", 1)[1].split("- run: |\n", 1)[1]
                            .split("\n      # A hand-started run also", 1)[0])

FAKE_GH = r'''#!/usr/bin/env bash
args="$*"
case "$args" in
  *"pulls?state=all"*) printf '%s' "$FAKE_PULLS" ;;
  *"/files"*) echo "README.md" ;;
  *"/comments -f body="*) printf '%s\n===\n' "$args" >> "$FAKE_LOG" ;;
  *"-X PATCH"*) printf '%s\n===\n' "$args" >> "$FAKE_LOG" ;;
  *"issues/3/comments?per_page"*".id"*) echo 4242 ;;
  *"issues/3/comments?per_page"*) echo 'Hi @cy <!-- welcome:first-pr -->' ;;
  *"comments?per_page"*) echo "" ;;
  *"art.json"*) echo '"https://github.com/connabyss/x/pull/1"' ;;
  *"search/issues"*) echo 0 ;;
esac
'''


def run_sweep(pulls):
    with tempfile.TemporaryDirectory() as tmp:
        gh = Path(tmp) / "gh"
        gh.write_text(FAKE_GH, encoding="utf-8")
        gh.chmod(gh.stat().st_mode | stat.S_IEXEC)
        log = Path(tmp) / "posts.log"
        log.write_text("", encoding="utf-8")
        env = dict(os.environ, PATH=f"{tmp}{os.pathsep}{os.environ['PATH']}", REPO="connabyss/x",
                   OWNER_LOGIN="connabyss", EASY="E", GUIDE="G", DISCUSS="D", AUTO="auto", ASK="what brought you here?", ASK_MARK="<!-- welcome:asked-door -->", NAME="X",
                   RELEASE_NOTE="", PLAYGROUND="", PLAY_URL="", TREE="T", SINCE="2026-12-01T12:00:00Z", FAKE_PULLS=pulls, FAKE_LOG=str(log))
        subprocess.run(["bash", "-c", PR_SCRIPT], env=env, check=True, capture_output=True, text=True)
        return log.read_text(encoding="utf-8").split("===\n")[:-1]


def test_first_issue_hello_asks_once():
    issue_job = FLOW.split("  first-issue:\n", 1)[1].split("\n  pull-requests:\n", 1)[0]
    assert "$ASK\n" in issue_job and "Skipping it is totally fine." in FLOW  # optional, never pushy
    # a re-run replays the same issues event: the marker already on the issue stops a second hello
    assert 'grep -qF "$ASK_MARK"' in issue_job and issue_job.index("$ASK_MARK") < issue_job.index('body="Hi @')
    # only the bot's own comments count, and the lookup is a plain assignment so set -e stops a failed read
    assert 'said=$(gh api --paginate "repos/$REPO/issues/$NUMBER/comments' in issue_job
    assert 'select(.user.login == "github-actions[bot]")' in issue_job
    assert 'grep -qF "$ASK_MARK" <<<"$said"' in issue_job


def test_only_fresh_merges_are_thanked():
    if sys.platform == "win32" or not shutil.which("bash"):
        return  # the workflow step is bash
    t = "\t2026-11-01T00:00:00Z\tfix: a thing (#9)\t\n"  # created_at, title, issues it closes
    posts = run_sweep("1\tamy\tUser\tclosed\t2026-12-02T01:00:00Z" + t   # merged yesterday: thanked
                      + "2\tben\tUser\tclosed\t2026-11-10T01:00:00Z" + t)  # merged weeks ago, just commented on
    assert len(posts) == 1, posts
    assert "issues/1/comments" in posts[0] and "Merged, your first one. Clean work. Thanks @amy." in posts[0]
    # CH 12-11 (connabyss PR 88): the title is never spliced into our sentence; (PF PR 189) it goes on its own line,
    # cleaned, and the description is never quoted
    assert "What landed: a thing.\n\nIt's in [README.md](T/blob/main/README.md) now." in posts[0]
    assert "made it in" not in posts[0] and "(#9)" not in posts[0] and "fix:" not in posts[0]
    assert "connabyss.github.io/room/" in posts[0]  # a first merge links the gene it earned


def landed(title, files=""):
    """Run the workflow's own "what landed" snippet on a PR title."""
    snip = FLOW.split('FILES="$files" python3 -c \'\n', 1)[1].split("\n          ' 2>/dev/null", 1)[0]
    # PYTHONIOENCODING: Windows prints with cp1252 otherwise, and the zero-width space after @ breaks it
    env = dict(os.environ, TITLE=title, FILES=files, PYTHONIOENCODING="utf-8")
    return subprocess.run([sys.executable, "-c", textwrap.dedent(snip)], env=env, check=True,
                          capture_output=True, text=True, encoding="utf-8").stdout.strip()


def test_the_thank_you_says_what_landed_from_the_title_never_the_description():
    # CH 12-11 (PF PR 189): the quoted first sentence of the description named the old problem as the change
    assert landed("docs(page): say the Graham wonder answer in plain words (#172)") == (
        "What landed: say the Graham wonder answer in plain words.")
    assert landed("feat!: Add lcm (closes #52)") == "What landed: Add lcm."
    assert landed("[WIP] fix: wipe the cache on exit.") == "What landed: wipe the cache on exit."  # "wipe" keeps its w
    assert landed("Fix the [docs link](https://x) for gcd") == "What landed: Fix the docs link for gcd."
    assert landed("fix: credit @bob") == "What landed: credit @\u200bbob."
    assert landed("Update", "tests/test_x.py\ndocs/User Guide.md\n") == "It changes `User Guide.md`."  # one word: the file
    assert landed("fix: x", "tests/test_x.py\n") == ""  # nothing to name: say nothing


def test_the_greeter_runs_every_job_it_took_over_on_its_own_schedule():
    # 12-11 structure audit: welcome, pr-desk, seats, stale-claims and feedback-followup became one robot. A job
    # gated on a cron that isn't in the on: block would never run again, so each gate must name a real one.
    import re
    triggers = FLOW.split("\non:\n", 1)[1].split("\n\n", 1)[0]
    crons = set(re.findall(r'- cron: "([^"]+)"', triggers))
    jobs = dict(re.findall(r"\n  ([\w-]+):\n    if: ([^\n]+)", FLOW))
    assert set(jobs) == {"first-issue", "pull-requests", "pr-desk", "feedback-followup", "seats", "stale-claims"}
    for name, gate in jobs.items():
        named = set(re.findall(r"github\.event\.schedule == '([^']+)'", gate))
        assert named <= crons, name
        if name not in ("first-issue", "pr-desk"):
            assert named, name  # a scheduled job names its slot
        if name != "first-issue":  # a hand start can pick one job, so recovering one never runs the others
            assert "inputs.job == 'all'" in gate and re.search(r"inputs\.job == '(?!all')[\w-]+'", gate), name
    assert "vars.SEATS_OFF != 'all'" in jobs["seats"]  # off means no clock read and no report either
    # each off switch also stops its job before a runner starts, as when it had its own workflow file
    for job, var in (("pr-desk", "PR_DESK_OFF"), ("feedback-followup", "FEEDBACK_OFF"), ("stale-claims", "STARTER_SHELF_OFF")):
        assert f"vars.{var} != 'true'" in jobs[job], job
    # a hand start with no pick runs only the hello-and-thanks sweep, as welcome.yml did before it took the others over
    assert re.search(r"job:\n(?:        [^\n]*\n)*?        default: hello-and-thanks\n", FLOW)
    flows = Path(__file__).resolve().parent.parent / ".github" / "workflows"
    assert not [f for f in ("pr-desk.yml", "seats.yml", "stale-claims.yml", "feedback-followup.yml")
                if (flows / f).exists()]
    hello = FLOW.split("\n  pr-desk:\n", 1)[0]  # hello and thanks never check anything out
    assert "actions/checkout" not in hello and "ref:" not in FLOW


if __name__ == "__main__":
    test_first_issue_hello_asks_once()
    test_only_fresh_merges_are_thanked()
    test_the_thank_you_says_what_landed_from_the_title_never_the_description()
    print("welcome check: ok")


def test_a_merge_turns_the_first_pr_hello_into_the_thank_you():
    # fluff audit 12-11: a stranger's first pull request ends with one robot comment, not a hello plus a thank-you
    if sys.platform == "win32" or not shutil.which("bash"):
        return  # the workflow step is bash
    posts = run_sweep("3\tcy\tUser\tclosed\t2026-12-02T01:00:00Z\t2026-11-01T00:00:00Z\tfix: a thing\t\n")
    assert len(posts) == 1 and "-X PATCH" in posts[0] and "issues/comments/4242" in posts[0], posts
    assert "Thanks @cy." in posts[0] and "<!-- welcome:merged -->" in posts[0]
    assert "<!-- welcome:first-pr -->" in posts[0] and "<!-- welcome:asked-door -->" in posts[0]  # marks kept


def test_a_coderabbit_review_skips_the_first_pr_hello():
    # CH on bite #371: the cheerful hello landed between two CodeRabbit reviews that found major bugs. Once a
    # review is in, the hello would read like it missed them, so the reviews lookup counts CodeRabbit's too.
    line = next(x for x in PR_SCRIPT.splitlines() if "select(.user.login ==" in x and "| .id" in x)
    assert '.user.login == \\"$OWNER_LOGIN\\"' in line and '.user.login == \\"coderabbitai[bot]\\"' in line
    # its quick summary comment is not a review: only the owner's comments mark $said, so first-timers still get
    # the hello (and its one question) on almost every pull request
    said = PR_SCRIPT.split('said=$(gh api --paginate "repos/$REPO/issues/$number/comments', 1)[1].split('body=""', 1)[0]
    assert "coderabbitai" not in said


def test_the_hello_promises_no_reply_it_cannot_keep():
    # the doorbell answers at the next check-in, which can be hours away: "a real reply is on its way" overpromised
    assert 'AUTO: "<sub>This hello is automatic.</sub>"' in FLOW
    assert "on its way" not in FLOW


def test_our_own_pull_requests_do_not_wake_the_sweep():
    # CH 12-10: every push to one of our own pull requests started codeql, which woke this sweep for nothing (it
    # skips the owner and bots). Only those branches are left out: a fork's pull request still wakes it right away.
    trig = FLOW.split("\non:\n", 1)[1].split("\n\n", 1)[0]
    run = trig.split("  workflow_run:\n", 1)[1].split("\n  schedule:", 1)[0]
    assert "workflows: [codeql]" in run and "types: [requested]" in run
    keys = [x.strip() for x in run.splitlines() if x.strip() and not x.strip().startswith("#")]  # live lines only
    assert 'branches-ignore: ["claude/**", "dependabot/**"]' in keys
    assert not any(k.startswith("branches:") for k in keys)  # an allow-list would drop forks' pull requests


def backfill():
    """The hand-started run's own code that takes the old quote out of past thank-yous, loaded without running it."""
    src = FLOW.split("python3 - <<'PY'\n", 1)[1].split("\n          PY\n", 1)[0]
    ns = {"__name__": "backfill"}
    exec(textwrap.dedent(src), ns)
    return ns


def test_a_hand_started_run_takes_the_old_quote_out_of_past_thank_yous():
    # CH 12-11 (PF PR 189): the live thank-yous with a quote get the "What landed" line instead, once, by the bot
    bf = backfill()
    old = ("Merged, your 15th across these repos. Thanks @200msEthan.\n\n> The Graham's number wonder answer said "
           "\"every new floor freezes one more digit on the right\".\n\nCloses #172. [Try it in the playground](P).\n"
           "<!-- welcome:merged -->")
    new = bf["fixed"](old, "docs(page): say the Graham wonder answer in plain words (#172)", "page/page.src.html\n")
    assert new == ("Merged, your 15th across these repos. Thanks @200msEthan.\n\nWhat landed: say the Graham wonder "
                   "answer in plain words.\n\nCloses #172. [Try it in the playground](P).\n<!-- welcome:merged -->")
    assert bf["fixed"](new, "x", "") is None  # already fixed: a second run leaves it alone
    two = "Merged. Thanks @a.\n\n> One line.\n> Two lines.\n\nCloses #3.\n<!-- welcome:merged -->"
    assert bf["fixed"](two, "fix: x", "tests/t.py\n") == "Merged. Thanks @a.\n\nCloses #3.\n<!-- welcome:merged -->"
    # the same words as a new thank-you, so old and new read alike
    for title, files in [("feat!: Add lcm (closes #52)", ""), ("[WIP] fix: wipe it.", ""), ("Update", "docs/A.md\n")]:
        assert bf["landed"](title, files) == landed(title, files)
