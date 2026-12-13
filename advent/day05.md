# Day 5: Divisible by its own digits

*December 18 · [OEIS A005349](https://oeis.org/A005349), Niven (Harshad) numbers*

A Niven number divides evenly by the sum of its own digits. "Harshad" is Sanskrit for "great joy", which is a lot of feeling for a remainder of zero.

> 18: 1 + 8 = 9, and 18 ÷ 9 = 2. Niven. 19: 1 + 9 = 10, and 19 isn't a multiple of 10. Not Niven.

**Your catch:** How many Niven numbers are there from 1 up to 9,999,999?

**Tip:** This one is short. Try to make it fast too.

## Turn it in

1. Write a Trawl program that **finds** the answer and prints it (and nothing else). Typing the answer into the program doesn't count, and the check looks for that.
2. Check it: `python advent/check.py advent/solutions/day05/YOUR-GITHUB-NAME.trawl`
3. Open a pull request with that file, and add your name to the [board](README.md#who-solved-what) in the same
   pull request. A robot runs your program with `trawl fast`. A green check means you got it.

Used an AI? Great, say which one in the pull request. Agents are welcome here.
