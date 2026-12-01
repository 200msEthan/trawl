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


def _scopes(line):
    """Return (scope, text) pairs a TextMate engine would give `line`.

    A small stand-in for VS Code's tokenizer: at each position the rule whose
    match starts first wins (ties go to the earlier rule), and a `."` line is
    handed to the `text-line` rule's nested patterns, the way the grammar does.
    Only `match` rules are needed, since the grammar has no begin/end rules.
    """
    grammar = _grammar()
    repo = grammar["repository"]

    def flat(rules):
        out = []
        for rule in rules:
            if "include" in rule:
                rule = repo[rule["include"][1:]]
            if "patterns" in rule and "match" not in rule:
                out.extend(flat(rule["patterns"]))
            else:
                out.append(rule)
        return out

    text_rx = re.compile(repo["text-line"]["match"])
    rules = flat(repo["text-line"]["captures"]["0"]["patterns"] if text_rx.match(line) else grammar["patterns"])
    rules = [r for r in rules if r is not repo["text-line"]]
    found, pos = [], 0
    while pos < len(line):
        best = None
        for rule in rules:
            m = re.compile(rule["match"]).search(line, pos)
            if m and m.end() > m.start() and (best is None or m.start() < best[1].start()):
                best = (rule, m)
        if best is None:
            break
        rule, m = best
        found.append((rule["name"], m.group(0).strip()))
        pos = m.end()
    return found


def test_word_right_before_a_comment_is_highlighted():
    # #61: the lexer strips `# copy` and runs `dup`, so `dup` is highlighted
    # and the rest stays a comment.
    assert _scopes("1 dup# copy") == [
        ("constant.numeric.trawl", "1"),
        ("support.function.trawl", "dup"),
        ("comment.line.number-sign.trawl", "# copy"),
    ]
    assert ("keyword.control.trawl", "then") in _scopes("1 if 2 then# done")
    assert _scopes("7 .# show it")[1:] == [
        ("support.function.output.trawl", "."),
        ("comment.line.number-sign.trawl", "# show it"),
    ]


def test_hash_stays_part_of_the_word_on_a_text_line():
    # On a line with `."` text, `#` is source, not a comment (SPEC section 1),
    # so `dup#` is one user word and must not light up as `dup`.
    scopes = _scopes('." hi" 1 dup# 2 then#')
    assert ("support.function.trawl", "dup") not in scopes
    assert ("keyword.control.trawl", "then") not in scopes
    assert not any(name.startswith("comment") for name, _ in scopes)


def test_code_rules_list_the_same_words_as_text_line_rules():
    # The code-line copies differ from the originals only in letting `#` end a word.
    repo = _grammar()["repository"]

    def loosen(rx):
        return rx.replace("(?!\\S)", "(?![^\\s#])")

    assert repo["structure-code"]["match"] == loosen(repo["structure"]["match"])
    assert [p["match"] for p in repo["builtin-code"]["patterns"]] == [
        loosen(p["match"]) for p in repo["builtin"]["patterns"]
    ]
