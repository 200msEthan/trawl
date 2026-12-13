# Day 10: Too big to brute force

*December 23 · [OEIS A005188](https://oeis.org/A005188), Narcissistic numbers*

A narcissistic number with k digits equals the sum of its digits, each raised to the power k.

> 153 = 1³ + 5³ + 3³. 9474 = 9⁴ + 4⁴ + 7⁴ + 4⁴.

**Your catch:** What is the largest narcissistic number with exactly 10 digits?

**Tip:** There are 9 billion 10-digit numbers. Don't check them. The sum only depends on which digits appear, not their order.

## Turn it in

1. Write a Trawl program that **finds** the answer and prints it (and nothing else). Typing the answer into the program doesn't count, and the check looks for that.
2. Check it: `python advent/check.py advent/solutions/day10/YOUR-GITHUB-NAME.trawl`
3. Open a pull request with that file, and add your name to the [board](README.md#who-solved-what) in the same
   pull request. A robot runs your program with `trawl fast`. A green check means you got it.

Used an AI? Great, say which one in the pull request. Agents are welcome here.
