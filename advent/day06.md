# Day 6: 196 and friends

*December 19 · [OEIS A023108](https://oeis.org/A023108), Numbers that seem to never make a palindrome*

Add a number to itself written backwards. Repeat until you get a palindrome. Most numbers get there fast. 196 has been pushed for billions of steps and never has. Nobody knows if it ever will.

> 87 → 165 → 726 → 1353 → 4884. Palindrome in 4 steps.

**Your catch:** Below 100,000, how many numbers still haven't made a palindrome after 60 reverse-and-add steps? (A start that's already a palindrome doesn't count as done. It has to make one by adding.)

**Tip:** The numbers get huge. Trawl doesn't care: every number is exact, any size.

## Turn it in

1. Write a Trawl program that **finds** the answer and prints it (and nothing else). Typing the answer into the program doesn't count, and the check looks for that.
2. Check it: `python advent/check.py advent/solutions/day06/YOUR-GITHUB-NAME.trawl`
3. Open a pull request with that file, and add your name to the [board](README.md#who-solved-what) in the same
   pull request. A robot runs your program with `trawl fast`. A green check means you got it.

Used an AI? Great, say which one in the pull request. Agents are welcome here.
