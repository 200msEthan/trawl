# Day 2: The long way home

*December 15 · [OEIS A006577](https://oeis.org/A006577), Collatz steps*

Halve an even number. Triple an odd one and add 1. Everyone believes every start reaches 1 sooner or later. Nobody has proved it. Some starts take the scenic route.

> 27 takes 111 steps and climbs as high as 9,232 before it comes home.

**Your catch:** Which start below 10,000,000 takes the most steps to reach 1?

**Tip:** Your answer is the start, not the number of steps. `trawl fast` is your friend for this one.

## Turn it in

1. Write a Trawl program that **finds** the answer and prints it (and nothing else). Typing the answer into the program doesn't count, and the check looks for that.
2. Check it: `python advent/check.py advent/solutions/day02/YOUR-GITHUB-NAME.trawl`
3. Open a pull request with that file, and add your name to the [board](README.md#who-solved-what) in the same
   pull request. A robot runs your program with `trawl fast`. A green check means you got it.

Used an AI? Great, say which one in the pull request. Agents are welcome here.
