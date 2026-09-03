import { LEVEL_XP_PER_LEVEL, AVATAR_STAGES } from '../constants';

export function levelFromLifetimeCoins(lifetimeCoins) {
  return Math.floor(Math.max(0, lifetimeCoins) / LEVEL_XP_PER_LEVEL) + 1;
}

export function levelProgress(lifetimeCoins) {
  const level = levelFromLifetimeCoins(lifetimeCoins);
  const intoLevel = Math.max(0, lifetimeCoins) - (level - 1) * LEVEL_XP_PER_LEVEL;
  return {
    level,
    intoLevel,
    needed: LEVEL_XP_PER_LEVEL,
    pct: Math.min(100, Math.round((intoLevel / LEVEL_XP_PER_LEVEL) * 100)),
  };
}

export function avatarForLevel(level) {
  let stage = AVATAR_STAGES[0];
  for (const s of AVATAR_STAGES) {
    if (level >= s.minLevel) stage = s;
  }
  return stage;
}

export function badgeCountForLevel(level) {
  return Math.floor(level / 5);
}

export function computeCoinsEarned(activity, amount) {
  if (!activity || !amount || amount <= 0 || !activity.rateAmount) return 0;
  const raw = (amount / activity.rateAmount) * activity.rateCoins;
  return Math.max(0, Math.round(raw));
}
