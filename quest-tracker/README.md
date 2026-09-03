# Quest Tracker

A gamified fitness/reward tracker with an RPG fantasy theme. Log real-world
activities (walking, running, push-ups, or anything custom) to earn coins,
then spend those coins on real-life rewards you define yourself (ice cream,
movie night, a lazy morning...). Level up, build streaks, and watch your
avatar grow as you go.

Pure frontend — React + Vite + Tailwind CSS, persisted entirely in the
browser's `localStorage`. No backend, no account, no network calls.

## Running it

```bash
npm install
npm run dev
```

Then open the printed `http://localhost:5173` URL. `npm run build` produces
a static `dist/` bundle you can host anywhere (Netlify, Vercel, GitHub
Pages, or just serve it with any static file server).

## How it works

- **Dashboard** — a game HUD: avatar, level, XP bar, coin balance, current
  streak, quick-add buttons for your activities, and today's log.
- **Quests (Activities)** — log progress against any activity (default:
  Walk, Run, Push-ups) via a manual form, or manage your own activities and
  their coin conversion rates (e.g. "1000 steps = 2 coins").
- **Shop** — spend coins on custom rewards you define. Buying with
  insufficient coins gives a shake + toast instead of silently failing.
- **Chronicle (History)** — a combined, filterable timeline of everything
  you've logged and bought.

### Game rules (configurable in `src/constants.js`)

- **Levels**: every 100 lifetime coins earned (spending doesn't lower your
  level) advances you one level. `LEVEL_XP_PER_LEVEL`.
- **Streaks**: logging at least one activity on consecutive calendar days
  increases your streak; missing a day resets it. Milestone bonuses (3/7/14/30
  days) award bonus coins once per streak chain. `STREAK_BONUS_MILESTONES`.
- **Avatar**: the avatar emoji/title evolves at level thresholds.
  `AVATAR_STAGES`.

All state lives under the `quest-tracker-state-v1` key in `localStorage` —
clearing site data resets progress.

## Project layout

```
src/
  constants.js          Default activities/rewards, level & streak tuning
  context/               Reducer + provider driving all game state
  utils/                 Date, level/coin math, localStorage helpers
  components/
    layout/               Sticky HUD header, bottom tab nav
    common/                Shared UI: cards, buttons, modals, toasts, level-up modal
    dashboard/             Home screen widgets
    activities/            Logging form + activity management
    shop/                  Reward shop + reward management
    history/               Combined activity/purchase timeline
```
