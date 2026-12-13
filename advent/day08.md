# Day 8: Mirror primes

*December 21 · [OEIS A002385](https://oeis.org/A002385), Palindromic primes*

Primes that read the same both ways. Every palindrome with an even number of digits is a multiple of 11, so 11 is the only even-length one.

> 2, 3, 5, 7, 11, 101, 131, 151, 181, 191, 313 …

**Your catch:** How many palindromic primes are there below 100,000,000,000?

**Tip:** Checking 100 billion numbers will take a while. Build the palindromes instead of searching for them.

## Turn it in

1. Write a Trawl program that **finds** the answer and prints it (and nothing else). Typing the answer into the program doesn't count, and the check looks for that.
2. Check it: `python advent/check.py advent/solutions/day08/YOUR-GITHUB-NAME.trawl`
3. Open a pull request with that file, and add your name to the [board](README.md#who-solved-what) in the same
   pull request. A robot runs your program with `trawl fast`. A green check means you got it.

Used an AI? Great, say which one in the pull request. Agents are welcome here.
