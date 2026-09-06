# Commonplace — a reading tracker

A reading tracker built around Ryan Holiday's own reading system: read
several books at once, capture the best passages/ideas from each one onto
tagged "commonplace cards" (his index-card catalog), keep a running log of
everything finished, and flag favorites to revisit later.

Pure frontend — React + Vite + Tailwind CSS, persisted entirely in the
browser's `localStorage`. No backend, no account, no network calls, no
external book-lookup API (you type in title/author/pages yourself).

## Running it

```bash
npm install
npm run dev
```

Then open the printed `http://localhost:5173` URL. `npm run build` produces
a static `dist/` bundle you can host anywhere (Netlify, Vercel, GitHub
Pages, or just serve it with any static file server).

## Deploying to Netlify

`netlify.toml` in this folder already has the build settings. This repo
holds multiple apps, so when connecting it on Netlify:

1. [app.netlify.com](https://app.netlify.com) → **Add new site** → **Import
   an existing project** → GitHub → authorize Netlify for this repo
   (`battzaa11/Bat`) if prompted.
2. Pick the `battzaa11/Bat` repo and branch.
3. Set **Base directory** to `reading-tracker` — Netlify will pick up
   `netlify.toml`'s build command (`npm run build`) and publish directory
   (`dist`) from there automatically.
4. Deploy. You'll get a live `https://<random-name>.netlify.app` URL (free
   to rename in Site settings), and it auto-redeploys on every future push
   to this branch.

## Testing

`tests/smoke.spec.js` is an end-to-end Playwright test covering the full
flow: add a book, capture a themed commonplace card, mark it finished with a
rating and one-line take, confirm it's browsable by theme and by book in the
Card Catalog, confirm it shows up in the yearly Reading Log, and confirm a
backdated favorite surfaces under "Due for a Reread".

```bash
npm test
```

This starts its own dev server automatically (see `playwright.config.js`).
If Playwright hasn't downloaded a browser yet, run `npx playwright install
chromium` first — or, if Chromium is already installed elsewhere on the
machine, point at it with
`PLAYWRIGHT_CHROMIUM_EXECUTABLE=/path/to/chrome npm test` instead of
downloading a second copy.

## How it works

- **Shelf** — books you're currently reading and books you want to read
  next. Tap a book to open its detail view: change its status, mark it
  finished (rating + a one-line take), toggle it as a favorite, and log a
  reread pass once it's finished.
- **Cards** — the commonplace box. Every passage or idea you've captured
  from a book, tagged with one or more themes (Ego, Discipline, Death,
  Stoicism, ...). Browse by theme, by source book, or search the text.
- **Log** — every finished book, grouped by year, with a per-year count,
  total pages, and average rating — like the annual reading list Ryan
  Holiday publishes. Favorites that haven't been reread in a while surface
  at the top under "Due for a Reread".

### Reread-due threshold

A favorite book is flagged as due for a reread once it's been more than
`REREAD_DUE_MONTHS` (default 12) since it was finished or last reread.
Tune this in `src/constants.js`.

All state lives under the `reading-tracker-state-v1` key in `localStorage`
— clearing site data resets it.

## Project layout

```
src/
  constants.js           Storage key, status labels, suggested themes, reread threshold
  context/                Reducer + provider driving all library state
  utils/                  Date helpers, localStorage helpers, yearly/reread stats
  components/
    layout/                 Sticky header, bottom tab nav
    common/                  Shared UI: index-card surface, buttons, modals, tags, stars
    shelf/                   Currently-reading/want-to-read lists, add form, book detail
    cards/                   Commonplace card catalog, add/edit form, theme filter
    log/                     Yearly reading log + reread-due list
```
