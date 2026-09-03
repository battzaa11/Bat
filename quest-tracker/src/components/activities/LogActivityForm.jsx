import { useMemo, useState } from 'react';
import { useGame } from '../../context/GameContext';
import { computeCoinsEarned } from '../../utils/game';
import FantasyButton from '../common/FantasyButton';

export default function LogActivityForm({ initialActivityId = null, onLogged, embedded = false }) {
  const { state, dispatch } = useGame();
  const activities = state.activities;
  const [activityId, setActivityId] = useState(initialActivityId || activities[0]?.id || '');
  const [amount, setAmount] = useState('');

  const activity = activities.find((a) => a.id === activityId);
  const numericAmount = Number(amount);
  const preview = useMemo(
    () => (activity && numericAmount > 0 ? computeCoinsEarned(activity, numericAmount) : 0),
    [activity, numericAmount]
  );

  if (activities.length === 0) {
    return <p className="text-sm text-ink-700">Add a quest activity first to start logging progress.</p>;
  }

  function handleSubmit(e) {
    e.preventDefault();
    if (!activity || !(numericAmount > 0)) return;
    dispatch({ type: 'LOG_ACTIVITY', activityId: activity.id, amount: numericAmount });
    setAmount('');
    onLogged?.();
  }

  return (
    <form onSubmit={handleSubmit} className={embedded ? '' : 'space-y-4'}>
      <div className="space-y-3">
        <div>
          <label className="mb-1 block text-xs font-semibold uppercase tracking-wide text-ink-700">Activity</label>
          <select
            value={activityId}
            onChange={(e) => setActivityId(e.target.value)}
            className="w-full rounded-lg border border-ink-700/30 bg-white/70 px-3 py-2 text-sm text-ink-900 focus:border-gold-600 focus:outline-none"
          >
            {activities.map((a) => (
              <option key={a.id} value={a.id}>
                {a.icon} {a.name}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label className="mb-1 block text-xs font-semibold uppercase tracking-wide text-ink-700">
            Amount {activity ? `(${activity.unit})` : ''}
          </label>
          <input
            type="number"
            min="0"
            inputMode="decimal"
            value={amount}
            onChange={(e) => setAmount(e.target.value)}
            placeholder={activity ? `e.g. ${activity.rateAmount}` : ''}
            className="w-full rounded-lg border border-ink-700/30 bg-white/70 px-3 py-2 text-sm text-ink-900 focus:border-gold-600 focus:outline-none"
          />
        </div>

        {activity && (
          <p className="text-xs text-ink-700">
            Rate: {activity.rateAmount} {activity.unit} = {activity.rateCoins} coins
          </p>
        )}
      </div>

      <div className="mt-4 flex items-center justify-between gap-3">
        <span className="font-fantasy text-sm font-bold text-gold-700">
          +{preview} coin{preview === 1 ? '' : 's'}
        </span>
        <FantasyButton type="submit" disabled={!(numericAmount > 0)}>
          Log Quest
        </FantasyButton>
      </div>
    </form>
  );
}
