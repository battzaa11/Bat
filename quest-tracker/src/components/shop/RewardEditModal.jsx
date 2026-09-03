import { useState } from 'react';
import { useGame } from '../../context/GameContext';
import { REWARD_EMOJI_CHOICES } from '../../constants';
import Modal from '../common/Modal';
import FantasyCard from '../common/FantasyCard';
import FantasyButton from '../common/FantasyButton';

const EMPTY = { name: '', icon: REWARD_EMOJI_CHOICES[0], cost: 10 };

export default function RewardEditModal({ open, onClose, reward }) {
  const { dispatch } = useGame();
  const [form, setForm] = useState(reward || EMPTY);

  function update(field, value) {
    setForm((f) => ({ ...f, [field]: value }));
  }

  function handleSubmit(e) {
    e.preventDefault();
    if (!form.name.trim() || !(form.cost > 0)) return;
    const payload = { name: form.name.trim(), icon: form.icon, cost: Number(form.cost) };
    if (reward) {
      dispatch({ type: 'UPDATE_REWARD', id: reward.id, patch: payload });
    } else {
      dispatch({ type: 'ADD_REWARD', reward: payload });
    }
    onClose();
  }

  return (
    <Modal open={open} onClose={onClose}>
      <FantasyCard className="p-6">
        <h3 className="mb-4 font-fantasy text-lg font-bold text-ink-900">{reward ? 'Edit Reward' : 'New Reward'}</h3>
        <form onSubmit={handleSubmit} className="space-y-3">
          <div>
            <label className="mb-1 block text-xs font-semibold uppercase tracking-wide text-ink-700">Name</label>
            <input
              value={form.name}
              onChange={(e) => update('name', e.target.value)}
              placeholder="e.g. Pizza Night"
              className="w-full rounded-lg border border-ink-700/30 bg-white/70 px-3 py-2 text-sm text-ink-900 focus:border-gold-600 focus:outline-none"
            />
          </div>

          <div>
            <label className="mb-1 block text-xs font-semibold uppercase tracking-wide text-ink-700">Icon</label>
            <div className="flex flex-wrap gap-1.5">
              {REWARD_EMOJI_CHOICES.map((emo) => (
                <button
                  type="button"
                  key={emo}
                  onClick={() => update('icon', emo)}
                  className={`flex h-9 w-9 items-center justify-center rounded-lg border text-lg ${
                    form.icon === emo ? 'border-gold-600 bg-gold-300/50' : 'border-ink-700/20 bg-white/50'
                  }`}
                >
                  {emo}
                </button>
              ))}
            </div>
          </div>

          <div>
            <label className="mb-1 block text-xs font-semibold uppercase tracking-wide text-ink-700">
              Cost (coins)
            </label>
            <input
              type="number"
              min="1"
              value={form.cost}
              onChange={(e) => update('cost', e.target.value)}
              className="w-full rounded-lg border border-ink-700/30 bg-white/70 px-3 py-2 text-sm text-ink-900 focus:border-gold-600 focus:outline-none"
            />
          </div>

          <div className="flex justify-end gap-2 pt-2">
            <FantasyButton type="button" variant="ghost" className="!text-ink-900 !border-ink-700/30" onClick={onClose}>
              Cancel
            </FantasyButton>
            <FantasyButton type="submit">{reward ? 'Save' : 'Add Reward'}</FantasyButton>
          </div>
        </form>
      </FantasyCard>
    </Modal>
  );
}
