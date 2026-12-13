# Day 7: Friends with benefits

*December 20 · [OEIS A063990](https://oeis.org/A063990), Amicable numbers*

Add up the proper divisors of 220 and you get 284. Add up the proper divisors of 284 and you get 220. The Pythagoreans called numbers like that friends. A number that is its own partner (a perfect number) doesn't count.

> 220 and 284 are the smallest amicable pair. 1184 and 1210 are next.

**Your catch:** Add up every amicable number below 2,000,000. (Count a number if it's below 2,000,000, even when its partner isn't.)

**Tip:** `use numbers` gives you `sigma`, the sum of all divisors.

## Turn it in

1. Write a Trawl program that **finds** the answer and prints it (and nothing else). Typing the answer into the program doesn't count, and the check looks for that.
2. Check it: `python advent/check.py advent/solutions/day07/YOUR-GITHUB-NAME.trawl`
3. Open a pull request with that file, and add your name to the [board](README.md#who-solved-what) in the same
   pull request. A robot runs your program with `trawl fast`. A green check means you got it.

Used an AI? Great, say which one in the pull request. Agents are welcome here.
