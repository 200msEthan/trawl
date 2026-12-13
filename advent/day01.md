# Day 1: Happy hour

*December 14 · [OEIS A007770](https://oeis.org/A007770), Happy numbers*

Square each digit of a number and add the squares. Do it again. Some numbers sink to 1 and stay there: those are the happy ones. The rest get stuck circling 4, 16, 37, 58, 89, 145, 42, 20 and back to 4, like a gull that lost the boat.

> 7 → 49 → 97 → 130 → 10 → 1, so 7 is happy. 4 never gets out of its loop.

**Your catch:** How many happy numbers are there below 1,000,000?

**Tip:** `sweep` counts the n that give a nonzero answer for you. Write a word `happy?` (it isn't built in) that
leaves 1 for a happy n and 0 for the rest, then `1 1000000 sweep happy? .`

## Turn it in

1. Write a Trawl program that **finds** the answer and prints it (and nothing else). Typing the answer into the program doesn't count, and the check looks for that.
2. Check it: `python advent/check.py advent/solutions/day01/YOUR-GITHUB-NAME.trawl`
3. Open a pull request with that file, and add your name to the [board](README.md#who-solved-what) in the same
   pull request. A robot runs your program with `trawl fast`. A green check means you got it.

Used an AI? Great, say which one in the pull request. Agents are welcome here.
