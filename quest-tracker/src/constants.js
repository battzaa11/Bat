// How many lifetime coins are needed per level. Configurable.
export const LEVEL_XP_PER_LEVEL = 100;

// Streak length -> bonus coins awarded once per streak chain when reached.
export const STREAK_BONUS_MILESTONES = [
  { days: 3, bonus: 10 },
  { days: 7, bonus: 30 },
  { days: 14, bonus: 60 },
  { days: 30, bonus: 150 },
];

export const DEFAULT_ACTIVITIES = [
  { id: 'walk', name: 'Walk', icon: '\u{1F6B6}', unit: 'steps', rateAmount: 1000, rateCoins: 2 },
  { id: 'run', name: 'Run', icon: '\u{1F3C3}', unit: 'km', rateAmount: 1, rateCoins: 10 },
  { id: 'pushups', name: 'Push-ups', icon: '\u{1F4AA}', unit: 'reps', rateAmount: 10, rateCoins: 2 },
];

export const DEFAULT_REWARDS = [
  { id: 'ice-cream', name: 'Ice Cream', icon: '\u{1F366}', cost: 50 },
  { id: 'movie-night', name: 'Movie Night', icon: '\u{1F3AC}', cost: 100 },
  { id: 'lazy-morning', name: 'Lazy Morning', icon: '\u{1F634}', cost: 30 },
  { id: 'new-game', name: 'New Game', icon: '\u{1F3AE}', cost: 300 },
];

// Avatar evolves as level rises. Highest matching minLevel wins.
export const AVATAR_STAGES = [
  { minLevel: 1, emoji: '\u{1F9CD}', title: 'Wanderer' },
  { minLevel: 3, emoji: '\u{1F9D9}', title: 'Apprentice' },
  { minLevel: 6, emoji: '\u{1F9DD}', title: 'Adventurer' },
  { minLevel: 10, emoji: '\u{1F9B8}', title: 'Hero' },
  { minLevel: 15, emoji: '\u{1F9DB}', title: 'Champion' },
  { minLevel: 20, emoji: '\u{1F409}', title: 'Legend' },
];

export const EMOJI_CHOICES = [
  '\u{1F6B6}', '\u{1F3C3}', '\u{1F4AA}', '\u{1F3CB}\u{FE0F}', '\u{1F9D8}', '\u{1F6B4}', '\u{1F3CA}',
  '\u{26F9}\u{FE0F}', '\u{1F93A}', '\u{1F9D7}', '\u{1F3D3}', '⚽', '\u{1F3C0}',
];

export const REWARD_EMOJI_CHOICES = [
  '\u{1F366}', '\u{1F3AC}', '\u{1F634}', '\u{1F3AE}', '☕', '\u{1F355}', '\u{1F4D9}',
  '\u{1F6CD}\u{FE0F}', '\u{1F3B5}', '\u{1F6C1}', '\u{1F36B}', '\u{1F37F}', '\u{1F3D6}\u{FE0F}',
];

export const STORAGE_KEY = 'quest-tracker-state-v1';
