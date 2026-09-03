import { useState } from 'react';
import { useGame } from '../../context/GameContext';
import FantasyButton from '../common/FantasyButton';
import ConfirmDialog from '../common/ConfirmDialog';
import RewardCard from './RewardCard';
import RewardEditModal from './RewardEditModal';

export default function ShopPage() {
  const { state, dispatch } = useGame();
  const [editTarget, setEditTarget] = useState(undefined);
  const [deleteTarget, setDeleteTarget] = useState(null);

  return (
    <div>
      <div className="mb-3 flex items-center justify-between">
        <h3 className="font-fantasy text-sm font-bold uppercase tracking-wide text-parchment-300">Reward Shop</h3>
        <FantasyButton variant="arcane" className="!px-3 !py-1.5 !text-xs" onClick={() => setEditTarget(null)}>
          + Add Reward
        </FantasyButton>
      </div>

      {state.rewards.length === 0 ? (
        <p className="text-sm text-parchment-500/70">No rewards yet. Add something you&rsquo;ll enjoy earning.</p>
      ) : (
        <div className="grid grid-cols-2 gap-3">
          {state.rewards.map((r) => (
            <RewardCard key={r.id} reward={r} onEdit={setEditTarget} onDelete={setDeleteTarget} />
          ))}
        </div>
      )}

      <RewardEditModal
        key={editTarget === undefined ? 'closed' : editTarget?.id || 'new'}
        open={editTarget !== undefined}
        reward={editTarget || null}
        onClose={() => setEditTarget(undefined)}
      />

      <ConfirmDialog
        open={deleteTarget !== null}
        title="Delete reward?"
        message={`"${deleteTarget?.name}" will be removed from the shop.`}
        onCancel={() => setDeleteTarget(null)}
        onConfirm={() => {
          dispatch({ type: 'DELETE_REWARD', id: deleteTarget.id });
          setDeleteTarget(null);
        }}
      />
    </div>
  );
}
