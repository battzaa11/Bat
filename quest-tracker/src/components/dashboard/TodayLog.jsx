import { useGame } from '../../context/GameContext';
import { todayStr, formatDisplayTime } from '../../utils/dates';
import FantasyCard from '../common/FantasyCard';

export default function TodayLog() {
  const { state } = useGame();
  const today = todayStr();
  const todaysLogs = state.logs.filter((l) => l.date === today);
  const totalToday = todaysLogs.reduce((sum, l) => sum + l.coinsEarned, 0);

  return (
    <FantasyCard className="p-5">
      <div className="mb-3 flex items-center justify-between">
        <h3 className="font-fantasy text-sm font-bold uppercase tracking-wide text-ink-900">Today&rsquo;s Quests</h3>
        <span className="font-fantasy text-sm font-bold text-gold-700">+{totalToday} coins</span>
      </div>

      {todaysLogs.length === 0 ? (
        <p className="text-sm text-ink-700">No quests logged yet today. Use Quick Add to begin!</p>
      ) : (
        <ul className="space-y-2">
          {todaysLogs.map((l) => (
            <li key={l.id} className="flex items-center justify-between rounded-lg bg-white/40 px-3 py-2 text-sm">
              <span className="flex items-center gap-2 text-ink-900">
                <span aria-hidden>{l.icon}</span>
                {l.amount} {l.unit} {l.activityName}
              </span>
              <span className="flex items-center gap-2">
                <span className="font-semibold text-gold-700">+{l.coinsEarned}</span>
                <span className="text-[11px] text-ink-700/70">{formatDisplayTime(l.timestamp)}</span>
              </span>
            </li>
          ))}
        </ul>
      )}
    </FantasyCard>
  );
}
