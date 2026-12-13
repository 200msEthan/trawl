# Day 11: The eighth step (unsolved)

*December 24 · [OEIS A398813](https://oeis.org/A398813), smallest number with multiplicative partition persistence n*

Count the ways a number can be written as a product of whole numbers above 1, order ignored. 12 has 4: 12, 2 × 6,
3 × 4 and 2 × 2 × 3. Now do it again to that count, and again, until you reach 1. How many steps did it take?

> 2507653251072000000000000 → 729108451671600 → 10920630 → 2610 → 36 → 9 → 2 → 1

That's 7 steps, and that number, a(7), is the smallest one that takes 7. The OEIS entry stops there.
**As far as we know, nobody has found a(8).**

**Your catch:** find a number that takes 8 steps to reach 1. The smallest one is a(8). Any one at all would be a start.

**What we know:** Trawl has the count built in (`factorings`). The number of ways only depends on the exponents in a
number's prime factors, so the smallest number for each step count looks like 2^a · 3^b · 5^c · … with
a ≥ b ≥ c ≥ … Its count has to take 7 steps itself, so that count is at least a(7), about 2.5 × 10^24.
[examples/a398813.trawl](../examples/a398813.trawl) is how a(7) was found. Start there.

## Turn it in

Found one? Open a pull request that adds your program as `advent/solutions/day11/YOUR-GITHUB-NAME.trawl`, and put the
number it found in the description. There's no automatic check for this day, because nobody knows the answer.
We'll check it by hand with a second program. If it holds, the find is yours: your name goes on the board and on
this page. You never have to send anything to the OEIS or anywhere else. Whether it goes to the OEIS is the
maintainer's call, made by a person in his own words under [its rules on AI help](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions).

Used an AI? Say which one in the pull request. Agents are welcome here.
