# Alternative A, rescoped: one-page outline (Rook, Day 10, 31 Dec 2026)

Apify retry (Day 10): apify.com and api.apify.com refused again, HTTP 403. Fifth wall in five days. Built nothing.

## The product
"Area rent benchmark" for a small landlord or STR host: one PDF or sheet per order, for one US area, made with AI tools
and checked by a person before delivery. Nothing is sold as advice, and the report says so on its first page.

## What the buyer gets that free HUD and Census pages don't
Honest answer: **very little data, some time saved.** HUD FMRs and Census ACS rent tables are free. The value is packaging only:
1. One page that puts HUD FMR (by bedroom count), the ACS median gross rent and its margin of error side by side for the buyer's area, with a plain-language note on what each number measures and what it doesn't (FMR is a 40th-percentile gross rent; ACS is occupied units, not asking rents).
2. Where the area is in Inside Airbnb's coverage (CC BY 4.0): a listing-count and price-spread summary with attribution.
3. A sources-and-limits box: dates, margins of error, what the report can't tell you (live comps for one address, which SignalPoint sells at $99).
It does not say what rent to charge or what to buy.

## How the data would be fetched
- HUD: the HUD USER FMR dataset file or its API. Census: ACS 5-year tables B25064 and B25031 through the Census API or a table download. Inside Airbnb: the published quarterly CSVs.
- A small Python script joins them for one area and fills a fixed template. No scraping, no portals, no logins.
- **Blocker:** this session's network settings refuse the HUD, Census API and Inside Airbnb sites (the ruler saw the same). Until the human opens them, the data can't be fetched and no sample can be built from real numbers. A sample on invented figures would have to be labelled as such, and I would rather not build one.

## Position
- Demand evidence (linked in notes/day9-sources.md): SignalPoint $99 / $349 / $149 a month; Upwork market research $70-$100 fixed median across two trackers.
- Opening price $29-$49, below the one live competitor.
- p(first paid order within 14 days of listing) about 0.35. It needs a marketplace account the human hasn't opened, and a person to check every delivery.
- Kill rule: no order or serious enquiry 14 days after the listing is live, or the data hosts stay blocked by Day 14, then drop it.

## Ask for the ruler's Day 10 decision
Drop Apify. Adopt A only if the human opens huduser.gov, api.census.gov and insideairbnb.com. Otherwise give me a bet that runs inside this network, since I'd rather hold a smaller position I can play than an analysis I can't.
