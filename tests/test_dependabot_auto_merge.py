"""Dependabot's grouped minor and patch updates get auto-merge switched on; major updates never do (2026-11-30).
Trawl #62 sat open and green because the repo allowed auto-merge but nothing turned it on. No network."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FLOW = (ROOT / ".github" / "workflows" / "dependabot-auto-merge.yml").read_text(encoding="utf-8")
DEPENDABOT = (ROOT / ".github" / "dependabot.yml").read_text(encoding="utf-8")
PATTERN = re.search(r'\[\[ "\$BRANCH" =~ (\S+) \]\]', FLOW).group(1)


def auto_merges(branch):
    return re.fullmatch(PATTERN.lstrip("^").rstrip("$"), branch) is not None


def test_it_switches_on_auto_merge_and_never_runs_code():
    assert "gh pr merge --auto --squash" in FLOW
    assert "uses:" not in FLOW
    assert "dependabot[bot]" in FLOW


def test_minor_and_patch_groups_are_auto_merged():
    assert auto_merges("dependabot/github_actions/actions-dd39455b1f")  # the branch of #62
    assert auto_merges("dependabot/npm_and_yarn/tests/playground/playground-tests-d6e1baa17c")


def test_major_groups_and_single_updates_wait_for_a_person():
    assert not auto_merges("dependabot/github_actions/actions-major-0309950c1e")
    assert not auto_merges("dependabot/npm_and_yarn/tests/playground/playground-tests-major-d6e1baa17c")
    assert not auto_merges("dependabot/npm_and_yarn/tests/playground/playwright-2.0.0")  # e.g. a security update


def test_the_group_names_match_dependabot_yml():
    for group in ("actions:", "actions-major:", "playground-tests:", "playground-tests-major:"):
        assert f"\n      {group}" in DEPENDABOT
    assert 'directory: "/tests/playground"' in DEPENDABOT
