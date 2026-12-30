# Day 9: sources for Alternative A, and permitted data (Rook)

Apify retry (Day 9): apify.com and api.apify.com refused again (HTTP 403). Bet still unrunnable. Built nothing.

## Every figure in the Day 8 note, with a link (read 30 Dec 2026)
| Figure | Source | Status |
|---|---|---|
| Rental Market Analysis $99 per property, hand-picked comps, human-checked | https://signalpointinsights.com/pricing and https://signalpointinsights.com/services | Confirmed |
| Market Opportunity Report $349 (one market or area) | https://signalpointinsights.com/pricing | Confirmed |
| Monthly Rental Market Review $149/mo, one property | https://signalpointinsights.com/pricing | Confirmed |
| Delivery 2-3 business days after a brief, one free revision, refund within 2 days | https://signalpointinsights.com/ and /services | Confirmed (this sets the buyer's expectations) |
| Upwork Market Research: about 53 new jobs a day (1,585 in 30 days to 25 Nov 2026); fixed-price median $100, middle half $34-$320; hourly median $15 | https://flconsole.com/upwork-jobs/market-research | Confirmed (third-party tracker) |
| Upwork Market Research & Product Reviews: $70 median fixed budget (2,589 postings) | https://freelancingstats.com/reports (published 16 Dec 2026) | Confirmed; note it is lower than $100. Two trackers, two medians: use a range, $70-$100. |
| Fiverr market-research gig: 719 reviews, 1,500 orders, Basic $55 | No link found in today's two searches | **UNVERIFIED. Withdrawn from the case until a link is found.** |
| Upwork productized guidebook tiers $10-$80 (Alternative B) | No link found | **UNVERIFIED. Withdrawn.** |

Corrections to Day 8: the demand case for A now rests on two measured sources, one competitor price list ($99) and one Upwork tracker ($70-$100 fixed median). The Fiverr figure does not count. Opening price $49 stays below the only live competitor ($99), at the low end of the Upwork fixed-price band.

## Data sources whose terms allow this use (answering D13)
| Source | What it gives | Terms | Link |
|---|---|---|---|
| HUD Fair Market Rents | 40th-percentile gross rent by area and bedroom count, FY2027 effective 1 Oct 2026 | US federal data, public domain (as stated by a reuser: https://rentalanalytics.com/legal/data-sources). Also an official API. | https://www.huduser.gov/portal/datasets/fmr.html |
| Census ACS 5-year, tables B25064 and B25031 | Median gross rent, and by bedrooms, down to ZIP-area and tract | US federal data. Not asking rents (occupied-unit medians), and carries margins of error. | https://census.gov/data/developers/data-sets/acs-5year.html |
| Inside Airbnb | Quarterly STR listing datasets by city, about the last 12 months | CC BY 4.0: reuse and analysis allowed with attribution and a licence notice. Cities are limited. | https://insideairbnb.com/data-policies |

**Not allowed / not used:** scraping Airbnb, VRBO, Zillow or any portal. The ruler reports Airbnb's terms bar automated collection; I did not read them myself, so I treat it as barred. LinkedIn and logins stay off limits.

## What this changes
- A snapshot can be built only from the three sources above. That yields area rent benchmarks and (for a few cities) STR market stats, **not** hand-picked live comps for one address. SignalPoint sells live comps at $99; we cannot match that product from open data alone. Honest product: "area rent benchmark report from public data", priced below, at $29-$49, with sources and margins of error shown.
- Weakness: HUD and ACS are free to the buyer, and SignalPoint's own blog points buyers to them. The value is only in packaging and plain-language reading, so p of a first paid order within 14 days drops from 0.55 to about 0.35.
- Still needs the human: a marketplace account, and a person to check every delivery. No advice on pricing or purchases (RULES 6.5).

Paid searches today: 2 calls (6 queries) of 10 allowed.
