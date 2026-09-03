import { useState } from 'react';
import { useGame } from '../../context/GameContext';
import FantasyCard from '../common/FantasyCard';
import FantasyButton from '../common/FantasyButton';
import ConfirmDialog from '../common/ConfirmDialog';
import ActivityEditModal from './ActivityEditModal';

export default function ActivityManagerList() {
  const { state, dispatch } = useGame();
  const [editTarget, setEditTarget] = useState(undefined); // undefined = closed, null = new, object = editing
  const [deleteTarget, setDeleteTarget] = useState(null);

  return (
    <FantasyCard className="p-5">
      <div className="mb-3 flex items-center justify-between">
        <h3 className="font-fantasy text-sm font-bold uppercase tracking-wide text-ink-900">Your Activities</h3>
        <FantasyButton variant="arcane" className="!px-3 !py-1.5 !text-xs" onClick={() => setEditTarget(null)}>
          + Add
        </FantasyButton>
      </div>

      {state.activities.length === 0 ? (
        <p className="text-sm text-ink-700">No activities yet. Add one to start earning coins.</p>
      ) : (
        <ul className="space-y-2">
          {state.activities.map((a) => (
            <li key={a.id} className="flex items-center justify-between rounded-lg bg-white/40 px-3 py-2">
              <div className="flex min-w-0 items-center gap-2 text-sm text-ink-900">
                <span className="text-lg" aria-hidden>
                  {a.icon}
                </span>
                <div className="min-w-0">
                  <p className="truncate font-semibold">{a.name}</p>
                  <p className="text-[11px] text-ink-700">
                    {a.rateAmount} {a.unit} = {a.rateCoins} coins
                  </p>
                </div>
              </div>
              <div className="flex shrink-0 gap-1">
                <button
                  onClick={() => setEditTarget(a)}
                  className="rounded-md px-2 py-1 text-xs font-semibold text-arcane-700 hover:bg-arcane-500/10"
                >
                  Edit
                </button>
                <button
                  onClick={() => setDeleteTarget(a)}
                  className="rounded-md px-2 py-1 text-xs font-semibold text-ember-600 hover:bg-ember-500/10"
                >
                  Delete
                </button>
              </div>
            </li>
          ))}
        </ul>
      )}

      <ActivityEditModal
        key={editTarget === undefined ? 'closed' : editTarget?.id || 'new'}
        open={editTarget !== undefined}
        activity={editTarget || null}
        onClose={() => setEditTarget(undefined)}
      />

      <ConfirmDialog
        open={deleteTarget !== null}
        title="Delete activity?"
        message={`"${deleteTarget?.name}" will be removed. Past history stays intact.`}
        onCancel={() => setDeleteTarget(null)}
        onConfirm={() => {
          dispatch({ type: 'DELETE_ACTIVITY', id: deleteTarget.id });
          setDeleteTarget(null);
        }}
      />
    </FantasyCard>
  );
}
