import { useMemo, useState } from 'react';
import { useGame } from '../../context/GameContext';
import { formatDisplayDate, formatDisplayTime } from '../../utils/dates';
import FantasyCard from '../common/FantasyCard';

const TYPE_FILTERS = [
  { id: 'all', label: 'All' },
  { id: 'activity', label: 'Quests' },
  { id: 'purchase', label: 'Purchases' },
];

export default function HistoryPage() {
  const { state } = useGame();
  const [typeFilter, setTypeFilter] = useState('all');
  const [fromDate, setFromDate] = useState('');
  const [toDate, setToDate] = useState('');

  const entries = useMemo(() => {
    const activityEntries = state.logs.map((l) => ({
      kind: 'activity',
      id: l.id,
      date: l.date,
      timestamp: l.timestamp,
      icon: l.icon,
      title: `${l.amount} ${l.unit} ${l.activityName}`,
      coinDelta: l.coinsEarned,
    }));
    const purchaseEntries = state.purchases.map((p) => ({
      kind: 'purchase',
      id: p.id,
      date: p.date,
      timestamp: p.timestamp,
      icon: p.icon,
      title: p.rewardName,
      coinDelta: -p.cost,
    }));

    let combined = [...activityEntries, ...purchaseEntries];
    if (typeFilter !== 'all') combined = combined.filter((e) => e.kind === typeFilter);
    if (fromDate) combined = combined.filter((e) => e.date >= fromDate);
    if (toDate) combined = combined.filter((e) => e.date <= toDate);

    return combined.sort((a, b) => new Date(b.timestamp) - new Date(a.timestamp));
  }, [state.logs, state.purchases, typeFilter, fromDate, toDate]);

  return (
    <div className="space-y-4">
      <FantasyCard className="p-4">
        <div className="flex flex-wrap items-center gap-2">
          {TYPE_FILTERS.map((f) => (
            <button
              key={f.id}
              onClick={() => setTypeFilter(f.id)}
              className={`rounded-full border px-3 py-1 text-xs font-semibold ${
                typeFilter === f.id
                  ? 'border-gold-600 bg-gold-300/60 text-ink-900'
                  : 'border-ink-700/20 bg-white/40 text-ink-700'
              }`}
            >
              {f.label}
            </button>
          ))}
        </div>
        <div className="mt-3 flex flex-wrap items-center gap-2 text-xs">
          <label className="flex items-center gap-1 text-ink-700">
            From
            <input
              type="date"
              value={fromDate}
              onChange={(e) => setFromDate(e.target.value)}
              className="rounded-md border border-ink-700/30 bg-white/70 px-2 py-1 text-ink-900"
            />
          </label>
          <label className="flex items-center gap-1 text-ink-700">
            To
            <input
              type="date"
              value={toDate}
              onChange={(e) => setToDate(e.target.value)}
              className="rounded-md border border-ink-700/30 bg-white/70 px-2 py-1 text-ink-900"
            />
          </label>
          {(fromDate || toDate) && (
            <button
              onClick={() => {
                setFromDate('');
                setToDate('');
              }}
              className="text-ember-600 underline"
            >
              Clear
            </button>
          )}
        </div>
      </FantasyCard>

      {entries.length === 0 ? (
        <p className="px-1 text-sm text-parchment-500/70">Nothing here yet.</p>
      ) : (
        <ul className="space-y-2">
          {entries.map((e) => (
            <li key={`${e.kind}-${e.id}`}>
              <FantasyCard className="flex items-center justify-between px-4 py-3">
                <div className="flex min-w-0 items-center gap-3">
                  <span className="text-xl" aria-hidden>
                    {e.icon}
                  </span>
                  <div className="min-w-0">
                    <p className="truncate text-sm font-semibold text-ink-900">{e.title}</p>
                    <p className="text-[11px] text-ink-700">
                      {formatDisplayDate(e.date)} · {formatDisplayTime(e.timestamp)}
                    </p>
                  </div>
                </div>
                <span
                  className={`shrink-0 font-fantasy text-sm font-bold ${
                    e.coinDelta >= 0 ? 'text-emerald-700' : 'text-ember-600'
                  }`}
                >
                  {e.coinDelta >= 0 ? '+' : ''}
                  {e.coinDelta}
                </span>
              </FantasyCard>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
