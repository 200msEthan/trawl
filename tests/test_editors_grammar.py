"""Smoke tests for the VS Code TextMate grammar (#6 follow-up).

These pin the three editor-only fixes asked for in review: a `."` line is
recognised even without a closing quote, every rule except the comment rule
stays active inside that line, and builtins match whole whitespace-delimited
words rather than prefixes of user words such as `prime?`.
"""
import json
import re
from pathlib import Path

GRAMMAR = Path(__file__).resolve().parents[1] / "editors" / "vscode" / "syntaxes" / "trawl.tmLanguage.json"


def _grammar():
    return json.loads(GRAMMAR.read_text(encoding="utf-8"))


def _pattern(rules, name):
    for rule in rules:
        if rule.get("include") == "#" + name:
            return rule
    raise AssertionError(f"missing include #{name}")


def test_text_line_consumes_line_without_closing_quote():
    repo = _grammar()["repository"]
    rx = re.compile(repo["text-line"]["match"])
    # An opening `."` whose closing quote is on the next line (SPEC section 1).
    assert rx.match('  ." hello # not a comment')
    assert rx.match(': greet ." hi" 1 dup . ;')


def test_text_line_keeps_every_rule_except_comment_active():
    repo = _grammar()["repository"]
    nested = repo["text-line"]["captures"]["0"]["patterns"]
    includes = {p["include"] for p in nested}
    assert includes == {
        "#text", "#definition", "#number", "#structure",
        "#structure-mark", "#builtin",
    }, includes
    assert "#comment" not in includes


def test_builtins_match_whole_words_only():
    repo = _grammar()["repository"]
    builtin_rx = re.compile(repo["builtin"]["patterns"][0]["match"])
    structure_rx = re.compile(repo["structure"]["match"])

    assert builtin_rx.search("10 dup .")
    # `prime` is a builtin, but `prime?` is a user word (lang.py wrapper hint).
    assert not builtin_rx.search("10 prime? .")
    assert builtin_rx.search("10 prime .")

    assert structure_rx.search("1 2 if 3 then")
    assert not structure_rx.search("1 2 iffy 3 nope")


def test_output_words_match_whole_words_only():
    # The output pattern (builtin["patterns"][2]) is the one pattern whose
    # whole-word guard had no test. `.s` and `emit` are builtins; the `?`
    # suffix makes `.s?` and `emit?` ordinary user words.
    repo = _grammar()["repository"]
    output_rx = re.compile(repo["builtin"]["patterns"][2]["match"])

    for line in (".s", "emit", ".", ".bed", ".pearls", "10 .s", "4 emit"):
        assert output_rx.search(line), line

    for line in (".s?", "emit?", "10 .s?", "4 emit?"):
        assert not output_rx.search(line), line
