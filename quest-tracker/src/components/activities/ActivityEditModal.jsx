import { useState } from 'react';
import { useGame } from '../../context/GameContext';
import { EMOJI_CHOICES } from '../../constants';
import Modal from '../common/Modal';
import FantasyCard from '../common/FantasyCard';
import FantasyButton from '../common/FantasyButton';

const EMPTY = { name: '', icon: EMOJI_CHOICES[0], unit: '', rateAmount: 1, rateCoins: 1 };

export default function ActivityEditModal({ open, onClose, activity }) {
  const { dispatch } = useGame();
  const [form, setForm] = useState(activity || EMPTY);

  function update(field, value) {
    setForm((f) => ({ ...f, [field]: value }));
  }

  function handleSubmit(e) {
    e.preventDefault();
    if (!form.name.trim() || !form.unit.trim() || !(form.rateAmount > 0) || !(form.rateCoins >= 0)) return;
    const payload = {
      name: form.name.trim(),
      icon: form.icon,
      unit: form.unit.trim(),
      rateAmount: Number(form.rateAmount),
      rateCoins: Number(form.rateCoins),
    };
    if (activity) {
      dispatch({ type: 'UPDATE_ACTIVITY', id: activity.id, patch: payload });
    } else {
      dispatch({ type: 'ADD_ACTIVITY', activity: payload });
    }
    onClose();
  }

  return (
    <Modal open={open} onClose={onClose}>
      <FantasyCard className="p-6">
        <h3 className="mb-4 font-fantasy text-lg font-bold text-ink-900">
          {activity ? 'Edit Activity' : 'New Activity'}
        </h3>
        <form onSubmit={handleSubmit} className="space-y-3">
          <div>
            <label className="mb-1 block text-xs font-semibold uppercase tracking-wide text-ink-700">Name</label>
            <input
              value={form.name}
              onChange={(e) => update('name', e.target.value)}
              placeholder="e.g. Swim"
              className="w-full rounded-lg border border-ink-700/30 bg-white/70 px-3 py-2 text-sm text-ink-900 focus:border-gold-600 focus:outline-none"
            />
          </div>

          <div>
            <label className="mb-1 block text-xs font-semibold uppercase tracking-wide text-ink-700">Icon</label>
            <div className="flex flex-wrap gap-1.5">
              {EMOJI_CHOICES.map((emo) => (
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
              Unit label (e.g. steps, km, reps)
            </label>
            <input
              value={form.unit}
              onChange={(e) => update('unit', e.target.value)}
              placeholder="e.g. laps"
              className="w-full rounded-lg border border-ink-700/30 bg-white/70 px-3 py-2 text-sm text-ink-900 focus:border-gold-600 focus:outline-none"
            />
          </div>

          <div className="flex items-center gap-2">
            <div className="flex-1">
              <label className="mb-1 block text-xs font-semibold uppercase tracking-wide text-ink-700">
                Units
              </label>
              <input
                type="number"
                min="0.01"
                step="any"
                value={form.rateAmount}
                onChange={(e) => update('rateAmount', e.target.value)}
                className="w-full rounded-lg border border-ink-700/30 bg-white/70 px-3 py-2 text-sm text-ink-900 focus:border-gold-600 focus:outline-none"
              />
            </div>
            <span className="mt-5 text-sm font-semibold text-ink-700">=</span>
            <div className="flex-1">
              <label className="mb-1 block text-xs font-semibold uppercase tracking-wide text-ink-700">Coins</label>
              <input
                type="number"
                min="0"
                step="any"
                value={form.rateCoins}
                onChange={(e) => update('rateCoins', e.target.value)}
                className="w-full rounded-lg border border-ink-700/30 bg-white/70 px-3 py-2 text-sm text-ink-900 focus:border-gold-600 focus:outline-none"
              />
            </div>
          </div>

          <div className="flex justify-end gap-2 pt-2">
            <FantasyButton type="button" variant="ghost" className="!text-ink-900 !border-ink-700/30" onClick={onClose}>
              Cancel
            </FantasyButton>
            <FantasyButton type="submit">{activity ? 'Save' : 'Add Activity'}</FantasyButton>
          </div>
        </form>
      </FantasyCard>
    </Modal>
  );
}
