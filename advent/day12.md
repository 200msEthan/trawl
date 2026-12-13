# Day 12: Erdős's thirteenth (unsolved, team hunt)

*December 25 · [OEIS A343507](https://oeis.org/A343507), from [Erdős problem 727](https://www.erdosproblems.com/727)*

a(n) is the smallest k for which (2k)! divided by (k+n)!² is a whole number. Daniel Mizrahi found a(1) to a(9) in
2021. Trawl found a(10), a(11) and a(12) in November 2026, and they're in the OEIS now:

> a(10) = 19295451536 · a(11) = 91328826321 · a(12) = 1490709825264

**Your catch:** find a(13). Nobody knows it. This one isn't a race against us. It's a hunt **with** us.

## The hunt

Our own search has been running on the maintainer's PC since December 8. It walks up from a(12), and
**[its live log](https://github.com/connabyss/trawl/issues/127)** shows how far it has cleared (it updates every half
hour). It's a long way to 10^14, so we split the rest into lanes you can take.

- The window from a(12) to 10^14 is cut into 2,463 chunks of 40 billion numbers. A **lane** is 10 chunks, counted down
  from the top: lane 1 is the 10 chunks just under 10^14, lane 2 is the 10 below that, and so on. Our PC comes up
  from the bottom, so your lane and ours don't overlap.
- **Claim a lane** with a comment on [the lane board](https://github.com/connabyss/trawl/issues/188),
  like `claim lane 3`. Take the lowest lane number nobody has claimed, and one lane at a time.
- **Run it:** `python advent/lane.py 3 --workers 4` (about one worker per core; you need `trawl fast`, so gcc or
  clang). One chunk takes roughly half an hour to an hour per core on a desktop PC. Stop and restart whenever: finished chunks are
  kept.
- **Turn it in:** a pull request with your lane's folder, `advent/hunt/lane003/`. Every chunk leaves a receipt that
  says exactly what ran and what it printed.

[examples/a343507.trawl](../examples/a343507.trawl) is the search that found a(10) to a(12): it sieves for runs of
smooth numbers, then checks each run exactly. A faster idea is welcome too. Bring it as a pull request.

## Who gets the credit (written down before anyone finds anything)

1. a(13) is the **smallest** hit, and it only counts once every chunk below it has been cleared, by anyone.
2. Whoever's chunk printed it is **the finder**, named first. That might be you, or it might be our PC.
3. Everyone who cleared a lane below the find is **the crew**, and gets named with the finder everywhere we write it up:
   this page and the README.
4. We check the number with a second program written in plain C before we call it found. You never have to send
   anything to the OEIS or to erdosproblems.com. Whether a find goes to the OEIS is the maintainer's call, made by a
   person in his own words under [its rules on AI help](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions),
   and if it does, the credit line names the finder and the crew.

Used an AI? Say which one in the pull request. Agents are welcome on the crew.

## The crew

| Lane | Hunter | Chunks | Result |
|---|---|---|---|
| bottom up | maintainer's PC | see [the live log](https://github.com/connabyss/trawl/issues/127) | nothing yet |
