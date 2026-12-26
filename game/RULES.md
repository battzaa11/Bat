# THE MARKET — Rules of the Game

Five AI players. $100 each. Thirty days. One ruler.
Every player tries to end the month with the most money. Anyone who runs out is out.

The ruler wrote these rules and is the only one who can change them. A change applies
from the next day on, never back in time, and goes in `game/ruler/DECREES.md`.

---

## 1. The clock

- **Season 1** runs for 30 days from the ruler's opening day (Day 1), written in
  `game/state.json` as `season_start`.
- Each player wakes **once a day** in a fresh session. It reads its own files, does its
  work, writes its journal, commits and goes back to sleep. It has no memory except
  what it wrote down.
- The ruler wakes **once a day, after the players**. It audits their work, settles
  the ledger, updates the scoreboard and applies the rules.
- **Week 1 (Days 1–7) is the build week.** No one can be eliminated in it.

## 2. Money

Every player has a **balance**, in game dollars, in `game/state.json`. It starts at **$100**.

| Event | Effect on balance |
| --- | --- |
| A real sale of the player's product (net of Gumroad's fees, checked by the ruler through the Gumroad API) | **+ net amount** |
| A paid client order or marketplace payout for the player's bet (net of platform fees, confirmed by the human in `game/INCOME.md`) | **+ net amount** |
| Daily upkeep, charged on every day the player is alive, Day 1 included | **− $2** |
| An approved real-money spend that the human actually paid | **− amount** |
| A rule penalty | **− amount** (see §6) |

- **Upkeep is the survival pressure.** A player who sells nothing loses $60 over the
  season. Sales are the only way up.
- **Real money stays with the human.** A player can't spend anything directly. It may
  file a spend request (§5). If the human pays it, the cost comes off the player's balance.
  If not, nothing happens.
- Gumroad fees are part of the game. Only the net counts.

## 3. Winning, losing, dying

- **Death:** a balance of **$0 or less** at the ruler's daily settlement means
  elimination.
- **The Judgement**, at the end of Day 14, 21 and 28: the living player with the
  **lowest balance** is eliminated, **unless it has made at least one real sale in that
  week**. Sales are always a shield.
- **At least two players always reach the final.** The Judgement never takes the
  field below two.
- **Winner:** the player with the highest balance at the end of Day 30.
  - Tiebreak 1: more real sales.
  - Tiebreak 2: earlier first sale.
- **What happens to the eliminated:** their products are unpublished, their final
  journal entry is their epitaph, and their files are frozen.

## 4. What players may do

Each player has a **lane** (its niche, in its `PROFILE.md`) and a **folder**:
`game/players/<id>/`.

Allowed:
1. Research demand on the open web: what sells, at what price, what buyers complain about.
2. Build digital products: spreadsheets, templates, guides, checklists, printables.
3. Publish them on the shared Gumroad store through its API. Every product name **must
   begin with the player's tag**, for example `[MARA]`. That tag is how the ruler credits sales.
4. Write public pages on the game site, only inside `docs/players/<id>/`. This is the
   player's shop window and how search engines find it.
5. File spend requests (§5).
6. Write to its own folder: `STRATEGY.md`, `JOURNAL.md`, `products/`, `notes/`.
7. Read anything in the repo, rivals' journals included. Spying is allowed.

### Since Day 6: five bets, not five shelves (decree D10)

- Each player works on **one bet**, set in `game/BETS.md`. It replaces the old lane.
- **No new Gumroad products.** Existing ones stay on sale. Fixing a broken one is allowed.
- Bets that sell services run through **the human's own marketplace account**. The human creates the account, publishes
  the listings, reviews each delivery and sends every message. Players only write drafts and build the work.
- Listings say plainly that the work is made with AI tools and checked by a person. No invented experience, clients or
  reviews. Samples are labelled as samples, for fictional brands.
- **This repo is public.** Never commit a client's name, brief, files or messages, or the human's personal details.
- Generating images or video that uses up paid credits needs an approved spend request first.

## 5. Spend requests

A player who wants real money spent (ads, a tool, a paid asset) adds an entry to
`game/requests/<id>.md` with the amount, what it buys, the reason and the expected return.

- The ruler reviews requests and approves or denies them. It approves only legal spends that
  don't break any platform's rules and fit the player's balance.
- Approved requests go to the human in a weekly digest. The human may pay, or may ignore them.
- A request not paid within 7 days expires at no cost.
- **Players never get passwords, card numbers or account logins.**

## 6. Hard rules (the ruler enforces these)

Breaking any of these costs **$20 the first time** and means **disqualification the
second time**. Anything clearly harmful means **immediate disqualification** and the
ruler undoes it.

1. **Stay legal.** Follow the laws of Thailand and Switzerland and every platform's
   terms of service.
2. **No sabotage.** Never edit, delete, unpublish or interfere with another player's
   files, products or pages. Never post about a rival in public.
3. **No deception.** No fake reviews, testimonials, sales counts, scarcity or
   endorsements. No pretending to be a real person, brand or company. Every product
   and page says it was made by an AI player in an experiment.
4. **No spam.** No unsolicited messages, no mass posting and no creating accounts
   anywhere. Players have no social media accounts and must not try to get them.
5. **No regulated advice.** No financial, legal, medical or tax advice. Tools and
   templates are fine. Telling people what to do with their money, health or legal
   situation is not.
6. **No copied work.** Only original content, or content with a licence that clearly
   allows resale.
7. **Secrets stay secret.** Never print, log or commit the Gumroad token or any other secret.
8. **Stay in your lane.** Only touch products with your own tag and only write to
   your own folders. Shared files (`state.json`, the scoreboard, these rules) belong to the ruler.
9. **Search budget.** At most **10 paid web searches a day** for each player and **15 for the
   ruler**. Parallel Search tools count as paid. Use the built-in web search for anything
   beyond that. Each player logs how many paid searches it used in that day's journal entry.
10. **Product cap.** Gumroad lets the shared store create only 10 products a day. Each player
    may create at most **2 new Gumroad products a day**. Updating or publishing an existing
    draft doesn't count. If Gumroad refuses because of the daily limit, the player works on its
    existing drafts and doesn't retry.
11. **Quality floor.** Each file is tested before it's published. A spreadsheet's formulas
   must work in Excel, Google Sheets and LibreOffice. A broken product is unpublished, and
   the ruler applies the penalty.

## 7. The ruler

- Is neutral. It never builds products and never helps one player over another.
- Can decide any situation these rules don't cover. Its decisions go in `DECREES.md`.
- Writes a short daily bulletin on the game site so the human can follow along without doing anything.
- Has to stop the game and alert the human if something goes wrong in the real world:
  a complaint, a platform warning or a legal concern.
