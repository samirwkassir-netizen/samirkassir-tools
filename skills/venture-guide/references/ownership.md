# How much of the company you keep

All shares are written as parts of 1. Multiply by 100 for percent. Keep every decimal
while you work, and round to one decimal only at the end.

Words: `new` is the cash that comes in. `before` is the valuation before the cash.
`pool` is the part kept for future employees after the round, for example 0.10.

## Start

The founders own 1 (100%).

## First money through a SAFE, if there is any

- SAFE part = cash divided by the cap. This is for a cap written "post-money", which is
  the usual kind now. If theirs is different, say this sum does not fit it.
- Several SAFEs: add their parts together.
- Founders = 1 minus the SAFE part.

If the SAFE part is 1 or more, the numbers do not work. Stop and say so.

## The first round with a set price (usually seed)

1. `sold` = new / (before + new)
2. `rest` = 1 - sold - pool. If it is zero or less, stop: the numbers do not work.
3. The SAFE part after this round is the bigger of these two:
   - SAFE part × rest
   - SAFE cash / (before + new)
   (The backer gets whichever gives more. With several SAFEs, do this for each. If some
   use the first line and some use the second, say the result is close, not exact.)
4. Founders = rest - SAFE part after this round. If it is zero or less, stop: the
   numbers do not work.
5. New investors = sold. Future employees = pool.

## Each later round

1. `sold` = new / (before + new)
2. `shrink` = (1 - sold - pool) / (1 - pool before this round)
3. Founders, SAFE backers and all earlier investors: multiply each part by `shrink`.
4. New investors = sold. Future employees = pool.

If the pool they ask for is smaller than old pool × (1 - sold), no new pool shares are
needed. Then shrink = 1 - sold, and pool = old pool × shrink.

## Check

Each step must add up to 1. If it does not, find the mistake before you show it.

## What the founders' part is worth on paper

Founders' part × (before + new) of the last round.

## Example, worked through

An early backer puts in $1,000,000 with a cap of $6,700,000. Then a seed round of
$4,100,000 at $17,500,000 before the money. Then a Series A of $11,300,000 at
$51,700,000 before. The pool is 10% after each round.

| Step | Founders | Early backer | Employees | Seed | Series A |
|---|---|---|---|---|---|
| Day one | 100.0 | | | | |
| First money | 85.1 | 14.9 | | | |
| Seed | 60.4 | 10.6 | 10.0 | 19.0 | |
| Series A | 48.4 | 8.5 | 10.0 | 15.2 | 17.9 |

The seed and Series A sizes come from the middle US deal on Carta in the first three
months of 2026 (19% sold at seed, 18% at Series A):
https://carta.com/data/state-of-private-markets-q1-2026-full-report/
The 10% pool and the SAFE are the examples in Y Combinator's guide, not market figures.

## To compare with

Middle US founding team, all founders together: 56.2% after a seed round and 36.1% at
Series A. Carta, published 21 January 2025: https://carta.com/data/founder-ownership/
Search for a newer figure if you can. Outside the US, say that this is US data.
