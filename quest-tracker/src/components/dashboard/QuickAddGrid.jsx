import { useState } from 'react';
import { useGame } from '../../context/GameContext';
import FantasyCard from '../common/FantasyCard';
import Modal from '../common/Modal';
import LogActivityForm from '../activities/LogActivityForm';

export default function QuickAddGrid() {
  const { state } = useGame();
  const [openActivityId, setOpenActivityId] = useState(null);

  if (state.activities.length === 0) return null;

  return (
    <div>
      <h3 className="mb-2 font-fantasy text-sm font-bold uppercase tracking-wide text-parchment-300">
        Quick Add
      </h3>
      <div className="grid grid-cols-3 gap-3">
        {state.activities.map((a) => (
          <button
            key={a.id}
            onClick={() => setOpenActivityId(a.id)}
            className="flex flex-col items-center gap-1 rounded-xl border border-gold-700/40 bg-ink-800/70 px-2 py-3 text-parchment-100 transition-transform active:scale-95 hover:border-gold-500/70 hover:shadow-glow-sm"
          >
            <span className="text-2xl" aria-hidden>
              {a.icon}
            </span>
            <span className="font-fantasy text-xs font-semibold">{a.name}</span>
          </button>
        ))}
      </div>

      <Modal open={openActivityId !== null} onClose={() => setOpenActivityId(null)}>
        <FantasyCard className="p-6">
          <h3 className="mb-4 font-fantasy text-lg font-bold text-ink-900">Log Quest Progress</h3>
          <LogActivityForm initialActivityId={openActivityId} onLogged={() => setOpenActivityId(null)} />
        </FantasyCard>
      </Modal>
    </div>
  );
}
