# The method, in words

This is the method the Mini Wealth Manager at samirkassir.me/wealth runs, written
out in words. Use these rules as they are. Do not add rules the tool does not have. Where the web search
finds something the tool cannot know (a rate, a price, an app), it changes the
options you show, never the rules below.

All sums are worked in US dollars. Convert each amount at today's rate and say
which rate and date you used.

## 1. The four jars: can you use the money?

Every pot of money gets one of four labels. The person picks; you do not guess.

| Jar | What it means | In the engine |
|---|---|---|
| **Anywhere** | You can take it all out today and use it in any country. | reachable today, can leave the country |
| **Only here** | You can spend it here, but you cannot easily send it abroad. | reachable today, cannot leave |
| **Bit by bit** | The bank only gives you a little at a time. | reachable only slowly |
| **Locked** | You can see it in your account, but you cannot take it out. | restricted |

For a Bit by bit pot, ask how much can come out each month. If they do not know, do
not put a date on it: call it "bit by bit, timing unknown".

## 2. What you can really use

- **Total**: everything, all jars.
- **Money you can really use**: Anywhere plus Only here. This is the number the whole
  plan is built on. Bit by bit and Locked money are not counted as savings.
- **Money that could be invested abroad**: Anywhere only.
- A Bit by bit pot with a monthly limit pays out on a schedule: by month m you could
  have the smaller of (the pot) and (the limit times m).
- If anything is Locked, say plainly: "You have X, and you can really use Y of it.
  Everything here is built on Y."

## 3. How fragile the money is (a score out of 100)

Four parts, each worth up to 25 points. Every input is something the person said.

1. **Locked or bit by bit**: (share that is Locked + 0.4 times the share that is Bit by bit),
   capped at 1, times 25.
2. **Cannot leave the country**: share in Only here, Bit by bit or Locked pots (anything that
   cannot be sent abroad), times 25.
3. **Everything in one place**: the biggest pot's share. Below 40% adds nothing;
   it rises to 25 points at 100%. Formula: (share minus 0.4) divided by 0.6, kept
   between 0 and 1, times 25.
4. **Currency that can suddenly lose value**: each currency gets a weight: US
   dollar 0; freely floating major currencies 0 (the Turkish lira 0.85); currencies
   pegged to the dollar 0.15; currencies priced at an official rate that differs
   from the street rate 1; anything else 0.8. Multiply each currency's share by its
   weight, add them up, times 25.

Round the total. You do not need to show the score unless asked; it sets the
rainy-day target.

## 4. The rainy-day target, in months

    months = round( 3 + (fragility score / 100) x 6 + income bonus )

Income bonus: no income, plus 3; income that changes month to month, plus 2;
steady income, plus 0. The result is never below 3 and never above 12.

Rainy-day target in money = monthly spending x months.

Only here money fills the rainy-day target first (it still pays local bills). Only what
is still missing comes out of Anywhere money. If Anywhere money cannot cover the rest, the
gap is the **shortfall**.

How long the money lasts: money you can really use divided by monthly spending.
Also give the same figure counting everything; the difference is money that will
not be there in a crisis.

## 5. Money in and out each month

- Left over each month = money in minus money out.
- If they spend more than comes in, that is the first problem, before anything else.
- If they have a goal (the thing they are saving for), the monthly amount it needs
  is its price divided by the months until they want it. Goals due within 36
  months are kept in safe money, never in shares.
- What is free to save or invest each month = what is left over minus what the
  goals need. If that is below zero, the goals use up all the money: say so and
  suggest moving the date or lowering the amount.
- If the goal and the rainy-day money cannot both be ready in time, say so. Show what waits,
  and for how long, in each case, and let them choose.

## 6. Which stage the person is at

- **Build income first** if they have no income, if income changes month to
  month, or if nothing is left at the end of the month.
- **Build the rainy-day money first** if the money they can really use covers fewer
  months than the target (or if they did not say what they spend).
- **Ready to invest** only when income is steady, the rainy-day money is in place,
  and money is left over each month.

The tool never tells someone to invest before the rainy-day money is in place.

## 7. The order of next steps

Build the list in this order, skipping any that do not apply, then give the person
the first three (the full list is fine on request).

1. **Close the monthly gap** (if they spend more than they get), or, with no income,
   say they are living on savings and how many months that lasts.
2. **Do not count locked money** (if anything is Locked).
3. **Put money into earning power first** (no income or irregular income): skills
   and income usually beat any fund at this size.
4. **Build up N months of rainy-day money** (if there is a shortfall): cash, or a
   fund of short US government loans.
5. **Open a second account somewhere else** if more than 70% of the money they can
   use is in one place and they can use at least $2,000.
6. **Set up a way to send money abroad** if more than 40% of all their money,
   Locked and Bit by bit included, cannot leave the country, and some Anywhere money exists. Test it with a small amount.
7. **Keep long-term money safe until income is steady** (if there is money beyond
   the rainy day but they are not ready to invest).
8. **If ready to invest**: if no broker is open to them, say the mix is a goal, not
   a shopping list; if they have no investing account, open one in their own name;
   then invest in two or three purchases, not twelve.
9. **Save the free monthly amount automatically**, on payday.
10. **Check it twice a year, then leave it alone.**

## 8. If they are ready to invest (only then)

The site suggests a level from four answers: how long until they need the money,
what they would do in a 30% fall, how steady the income is, and how many months
of money they can use. Under two years always means Cautious; "I would sell"
moves Growth down to Balanced. The mixes are round numbers:

| Level | Shares (world, emerging, property) | Bonds and safe money |
|---|---|---|
| Cautious | 25% | 75% |
| Balanced | 60% | 40% |
| Growth | 96% | 4% |

A little gold (3 to 10%) is added only when the fragility score is 10 or more.
For people who are not US citizens or residents, the site shows Irish-domiciled
(UCITS) index funds, because of US withholding and estate tax rules. Use this as
the shape of the search, not as a pick.

## What the site cannot do, and the skill does

The site uses fixed exchange rates and checked fund costs from October 2026, and
nothing about the person's country. The skill keeps every rule above and adds,
with sources and dates: where rainy-day money can sit in their country and what it
pays, which accounts and apps residents can open, the real price of their goal,
and, only if they are ready, low-cost broad funds available to residents.
