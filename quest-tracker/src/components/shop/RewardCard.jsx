import { useGame } from '../../context/GameContext';
import FantasyCard from '../common/FantasyCard';
import FantasyButton from '../common/FantasyButton';

export default function RewardCard({ reward, onEdit, onDelete }) {
  const { state, dispatch } = useGame();
  const affordable = state.coins >= reward.cost;

  return (
    <FantasyCard className={`flex flex-col p-4 ${affordable ? '' : 'opacity-80'}`}>
      <div className="flex items-start justify-between">
        <span className="text-3xl" aria-hidden>
          {reward.icon}
        </span>
        <div className="flex gap-1">
          <button
            onClick={() => onEdit(reward)}
            className="rounded-md px-1.5 py-0.5 text-[11px] font-semibold text-arcane-700 hover:bg-arcane-500/10"
          >
            Edit
          </button>
          <button
            onClick={() => onDelete(reward)}
            className="rounded-md px-1.5 py-0.5 text-[11px] font-semibold text-ember-600 hover:bg-ember-500/10"
          >
            Del
          </button>
        </div>
      </div>
      <p className="mt-2 font-fantasy text-sm font-bold text-ink-900">{reward.name}</p>
      <p className="text-xs font-semibold text-gold-700">{reward.cost} coins</p>
      <FantasyButton
        variant={affordable ? 'gold' : 'ghost'}
        className="mt-3"
        onClick={() => dispatch({ type: 'BUY_REWARD', rewardId: reward.id })}
      >
        {affordable ? 'Claim' : 'Locked'}
      </FantasyButton>
    </FantasyCard>
  );
}
