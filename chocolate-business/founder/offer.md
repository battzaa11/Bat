# Offer: chocolate workshops in Korat

Method: the Offers lens (`founder-board/lenses.md`, a summary of ideas from
*$100M Offers*). **Limits:** no consumer panel, no board review and no customer
reviews were available, so the problem list is built from the competitor
research, the plan and common sense about first-time guests. Check it against
real guests in March.

## 1. Problems, in the guest's words

Before booking
1. "I've never made chocolate. Mine will look bad."
2. "1,190 baht is a lot for an afternoon."
3. "The cafe candle workshop is only 239 baht."
4. "Going to someone's house feels strange. Is it a real business?"
5. "Who is this person? Can they really teach?"
6. "Where do I park / how do I find it?"
7. "My friends can't all come on the same day."
8. "I might have to cancel."
9. "I have a nut allergy."
10. (Teens 15-17) "My parents need to say yes."

During
11. "I don't want a long lecture."
12. "It's so hot, will the chocolate even work?"
13. "I want nice photos but my hands will be busy."
14. "What if I'm slower than the others?"

After
15. "It will melt on the way home."
16. "What do I do with 12 bonbons?"
17. "I'll forget how to do it."
18. "What if mine crack or aren't shiny?"
19. "It's over and I have nothing to show for it."

## 2. Solutions, scored

Value to guest 1-5, cost to deliver 1-5 (1 = cheap). Kept = high value, low
cost.

| # | solution | answers | value | cost | keep |
| --- | --- | --- | ---: | ---: | --- |
| A | No experience needed: chocolate tempered for you | 1, 11, 14 | 5 | 1 | core |
| B | Shiny-chocolate promise (replacement box) | 1, 18 | 5 | 1 | guarantee |
| C | Photos sent on LINE | 13, 19 | 4 | 1 | bonus |
| D | Cool pack for the trip home | 12, 15 | 4 | 2 | bonus |
| E | Gift-ready box, ribbon, card (bonbons) | 2, 16 | 4 | 2 | bonus |
| F | Recipe / flavour card, Thai and English | 17 | 3 | 1 | bonus |
| G | Free date change once, 48 h ahead | 8 | 3 | 1 | policy |
| H | Real photos of the room, map pin, parking note when booking | 4, 6 | 4 | 1 | booking info |
| I | Short story of training (school, Swiss internship, mentor) | 5 | 4 | 1 | marketing |
| J | Private session for a group of 4-6 | 7 | 3 | 1 | ladder (pricing.md) |
| K | Allergy question at booking | 9 | 4 | 1 | booking info |
| L | Parent info message for under-18s | 10 | 3 | 1 | booking info |
| M | Free extra bar per guest until 30 April | 2 | 3 | 2 | opening offer |
| N | Insulated cool bag (instead of cool pack) | 15 | 3 | 3 | dropped: cost |
| O | Hand-cooled marble / AC kept at 20-22 °C | 12 | 3 | 2 | operations |
| P | Cheaper short 30-min version to match cafes | 3 | 2 | 2 | dropped: competes on price |

On problem 3 (cheap cafe DIY): **do not compete on price.** The answer is that
this is a different thing: a real class with a take-home box worth giving.

## 3. The stack

- **Core:** the outcome, not the ingredients. Bar Lab: "3 chocolate bars you
  designed, with Thai flavours". Bonbon Party: "12 shiny bonbons like a
  chocolate-shop window, made by your own hands".
- **Bonuses:** photos on LINE (C), cool pack (D), gift-ready box (E, bonbon),
  recipe or flavour card (F).
- **Guarantee:** shiny-chocolate promise (B). Plus a free date change (G).
- **Urgency and scarcity, all true:** 6 seats per session (real room limit);
  school-holiday dates only until mid-May; opening gift ends 30 April 2027;
  the whole season ends in early July.
- **Names:** "Thai Flavours Chocolate Bar Lab" and "Bonbon Party". (Brand name
  for the business: later, `/founder-brand`.)

## 4. Costs (estimates)

| extra | per bar guest | per bonbon guest |
| --- | ---: | ---: |
| Cool pack | 15 | 30 |
| Gift ribbon and card | - | 20 |
| Recipe / flavour card print | 5 | 5 |
| Guarantee reserve (replacement box ~200 THB x 10% claims) | - | 20 |
| Photos | 0 (your time) | 0 (your time) |
| **Total** | **20** | **75** |

Blended (60/40): **+42 THB per guest**, added to `numbers.json`. CFO tool:
each guest now leaves **498 THB** (was 540); profit by July **about 62,700
THB** (was 68,000), about 5,300 THB less for the season. The extras pay for
themselves with **about 11 more guests** (about 9% more): at 15% more guests,
profit is about 72,200 THB. The opening gift (one extra bar until 30 April) is
not in these numbers: roughly 40-60 THB per guest in April.

## 5. Value equation (1-10, higher is better for the guest)

| | before | after | what moved it |
| --- | ---: | ---: | --- |
| Dream outcome | 6 | 8 | Gift-ready box (E), photos (C): something to give and to show |
| Likelihood of success | 4 | 7 | No experience needed (A), shiny promise (B), training story (I) |
| Time to result (fast = high) | 8 | 8 | Already same-day; unchanged |
| Effort and sacrifice (low = high) | 6 | 8 | Cool pack (D), date change (G), booking info (H, K) |

Biggest change: **likelihood**. A new teacher with no reviews is the weakest
point; the promise and the photos from March test sessions are the fix.

## 6. Re-test

**Not done.** `/founder-consumer --quick` has not run, so there is no buy rate
before or after. Real test instead: show both pitches (`pitch-v1.md`,
`pitch.md`) to March test guests and friends, and ask which they would book
and why.

Claims check: no health claims; the "Swiss-trained" wording is true
(culinary training and internship in Switzerland), but do not say "Swiss
chocolate" unless the chocolate is Swiss. Not legal advice.

## 7. Changes after the quick panel (13 December 2026)

From the panel (`panel/results.md`, simulated buyers) and the founder's
decisions:

- **Chocolate Painting added** (45 min, 390 THB): the panel's top choice
  (7 of 12 buyers). Lead with it.
- **Bar Lab now teaches tempering:** a quick, easy tempering section (guests
  temper a small batch themselves) before making the bars. Answers the
  "learners" who said tempered-for-you means they learn nothing. About 2
  hours instead of 1.5; price stays 690 THB. Bonus: a tempering card to try at
  home.
- **Bonbons sold first, workshop later:** sell handmade bonbon boxes so people
  can see and taste the result. That builds trust (the second reason people
  passed) and shows what a Bonbon Party makes. The Bonbon Party opens later,
  or as private group bookings. Selling packaged food brings in the Thai food
  rules (possible FDA / อย. registration): check with the Nakhon Ratchasima
  provincial public health office before selling.
- Still open from the panel: a friends or student price, and real reviews and
  videos from the March test sessions.
