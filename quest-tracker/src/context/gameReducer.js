import { DEFAULT_ACTIVITIES, DEFAULT_REWARDS, STREAK_BONUS_MILESTONES } from '../constants';
import { todayStr, isYesterday } from '../utils/dates';
import { computeCoinsEarned, levelFromLifetimeCoins } from '../utils/game';

function uid() {
  if (typeof crypto !== 'undefined' && crypto.randomUUID) return crypto.randomUUID();
  return `id-${Date.now()}-${Math.random().toString(16).slice(2)}`;
}

export function createInitialState(loaded) {
  const base = {
    coins: 0,
    lifetimeCoins: 0,
    activities: DEFAULT_ACTIVITIES,
    rewards: DEFAULT_REWARDS,
    logs: [],
    purchases: [],
    streak: { current: 0, longest: 0, lastLoggedDate: null, claimedMilestones: [] },
  };
  const merged = loaded ? { ...base, ...loaded, streak: { ...base.streak, ...(loaded.streak || {}) } } : base;
  return { ...merged, events: [] };
}

function pushEvent(events, event) {
  return [...events, { id: uid(), ...event }];
}

export function gameReducer(state, action) {
  switch (action.type) {
    case 'LOG_ACTIVITY': {
      const activity = state.activities.find((a) => a.id === action.activityId);
      if (!activity || !action.amount || action.amount <= 0) return state;

      const coinsEarned = computeCoinsEarned(activity, action.amount);
      const now = new Date();
      const dateStr = todayStr(now);

      let { current, longest, lastLoggedDate, claimedMilestones } = state.streak;
      if (lastLoggedDate === dateStr) {
        // already logged something today — streak stays as-is
      } else if (lastLoggedDate && isYesterday(lastLoggedDate, dateStr)) {
        current += 1;
      } else {
        current = 1;
        claimedMilestones = [];
      }
      lastLoggedDate = dateStr;
      longest = Math.max(longest, current);

      let events = pushEvent(state.events, { type: 'coins', amount: coinsEarned, label: activity.name });

      let bonusCoins = 0;
      const milestone = STREAK_BONUS_MILESTONES.find((m) => m.days === current);
      if (milestone && !claimedMilestones.includes(milestone.days)) {
        bonusCoins = milestone.bonus;
        claimedMilestones = [...claimedMilestones, milestone.days];
        events = pushEvent(events, { type: 'streak', days: current, bonus: bonusCoins });
      }

      const totalAdded = coinsEarned + bonusCoins;
      const newLifetime = state.lifetimeCoins + totalAdded;
      const oldLevel = levelFromLifetimeCoins(state.lifetimeCoins);
      const newLevel = levelFromLifetimeCoins(newLifetime);
      if (newLevel > oldLevel) {
        events = pushEvent(events, { type: 'levelup', level: newLevel });
      }

      const log = {
        id: uid(),
        activityId: activity.id,
        activityName: activity.name,
        icon: activity.icon,
        unit: activity.unit,
        amount: action.amount,
        coinsEarned,
        date: dateStr,
        timestamp: now.toISOString(),
      };

      return {
        ...state,
        coins: state.coins + totalAdded,
        lifetimeCoins: newLifetime,
        logs: [log, ...state.logs],
        streak: { current, longest, lastLoggedDate, claimedMilestones },
        events,
      };
    }

    case 'BUY_REWARD': {
      const reward = state.rewards.find((r) => r.id === action.rewardId);
      if (!reward) return state;

      if (state.coins < reward.cost) {
        return {
          ...state,
          events: pushEvent(state.events, {
            type: 'insufficient',
            label: reward.name,
            needed: reward.cost - state.coins,
          }),
        };
      }

      const now = new Date();
      const purchase = {
        id: uid(),
        rewardId: reward.id,
        rewardName: reward.name,
        icon: reward.icon,
        cost: reward.cost,
        date: todayStr(now),
        timestamp: now.toISOString(),
      };

      return {
        ...state,
        coins: state.coins - reward.cost,
        purchases: [purchase, ...state.purchases],
        events: pushEvent(state.events, { type: 'purchase', label: reward.name, cost: reward.cost }),
      };
    }

    case 'ACK_EVENT':
      return { ...state, events: state.events.filter((e) => e.id !== action.id) };

    case 'ADD_ACTIVITY':
      return { ...state, activities: [...state.activities, { ...action.activity, id: uid() }] };

    case 'UPDATE_ACTIVITY':
      return {
        ...state,
        activities: state.activities.map((a) => (a.id === action.id ? { ...a, ...action.patch } : a)),
      };

    case 'DELETE_ACTIVITY':
      return { ...state, activities: state.activities.filter((a) => a.id !== action.id) };

    case 'ADD_REWARD':
      return { ...state, rewards: [...state.rewards, { ...action.reward, id: uid() }] };

    case 'UPDATE_REWARD':
      return {
        ...state,
        rewards: state.rewards.map((r) => (r.id === action.id ? { ...r, ...action.patch } : r)),
      };

    case 'DELETE_REWARD':
      return { ...state, rewards: state.rewards.filter((r) => r.id !== action.id) };

    default:
      return state;
  }
}
