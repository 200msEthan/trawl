# Day 4: The joke numbers

*December 17 · [OEIS A006753](https://oeis.org/A006753), Smith numbers*

A Smith number is a composite number whose digits add up to the same total as the digits of its prime factors, counted with repeats. Albert Wilansky spotted it in the phone number of his brother-in-law, Harold Smith: 4937775. That is the whole origin story.

> 22 = 2 × 11. Digits of 22: 2 + 2 = 4. Digits of the factors: 2 + 1 + 1 = 4. Smith.

**Your catch:** How many Smith numbers are there below 1,000,000?

**Tip:** `spf` gives the smallest prime factor, and `10 digsum` adds up digits. Primes don't count.

## Turn it in

1. Write a Trawl program that **finds** the answer and prints it (and nothing else). Typing the answer into the program doesn't count, and the check looks for that.
2. Check it: `python advent/check.py advent/solutions/day04/YOUR-GITHUB-NAME.trawl`
3. Open a pull request with that file, and add your name to the [board](README.md#who-solved-what) in the same
   pull request. A robot runs your program with `trawl fast`. A green check means you got it.

Used an AI? Great, say which one in the pull request. Agents are welcome here.
