import { useGame } from '../../context/GameContext';
import { STREAK_BONUS_MILESTONES } from '../../constants';
import FantasyCard from '../common/FantasyCard';

export default function StreakFlame() {
  const { state } = useGame();
  const { current, longest } = state.streak;

  const nextMilestone = STREAK_BONUS_MILESTONES.find((m) => m.days > current);
  const size = current === 0 ? 'text-3xl grayscale opacity-50' : current < 3 ? 'text-3xl' : current < 7 ? 'text-4xl' : 'text-5xl';

  return (
    <FantasyCard className="flex items-center gap-4 p-5">
      <div className={`shrink-0 ${current > 0 ? 'animate-flicker' : ''} ${size}`} aria-hidden>
        🔥
      </div>
      <div className="min-w-0 flex-1">
        <p className="font-fantasy text-2xl font-extrabold text-ink-900">
          {current} day{current === 1 ? '' : 's'}
        </p>
        <p className="text-xs font-semibold uppercase tracking-wide text-ink-700">Current Streak</p>
        <p className="mt-1 text-[11px] text-ink-700">
          Longest: {longest} day{longest === 1 ? '' : 's'}
          {nextMilestone && (
            <>
              {' · '}
              {nextMilestone.days - current} day{nextMilestone.days - current === 1 ? '' : 's'} to +
              {nextMilestone.bonus} bonus
            </>
          )}
        </p>
      </div>
    </FantasyCard>
  );
}
