# Day 9: Kaprekar's split

*December 22 · [OEIS A006886](https://oeis.org/A006886), Kaprekar numbers*

Square a number, cut the digits into a left half and a right half, add the halves. If you get the number back, it's a Kaprekar number. The right part can't be all zeros.

> 45² = 2025, and 20 + 25 = 45. 297² = 88209, and 88 + 209 = 297. 1 counts too: 1² = 1 = 0 + 1.

**Your catch:** Add up every Kaprekar number below 10,000,000.

**Tip:** Try every place to cut, not just the middle. 4879² = 23804641 and 238 + 4641 = 4879.

## Turn it in

1. Write a Trawl program that **finds** the answer and prints it (and nothing else). Typing the answer into the program doesn't count, and the check looks for that.
2. Check it: `python advent/check.py advent/solutions/day09/YOUR-GITHUB-NAME.trawl`
3. Open a pull request with that file, and add your name to the [board](README.md#who-solved-what) in the same
   pull request. A robot runs your program with `trawl fast`. A green check means you got it.

Used an AI? Great, say which one in the pull request. Agents are welcome here.
