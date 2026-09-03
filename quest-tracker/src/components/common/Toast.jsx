const STYLES = {
  coins: {
    icon: '🪙',
    border: 'border-gold-500/70',
    ring: 'shadow-glow-sm',
    text: (e) => `+${e.amount} coin${e.amount === 1 ? '' : 's'} from ${e.label}`,
  },
  streak: {
    icon: '🔥',
    border: 'border-ember-500/70',
    ring: 'shadow-glow-ember',
    text: (e) => `${e.days}-day streak bonus! +${e.bonus} coins`,
  },
  purchase: {
    icon: '✨',
    border: 'border-mana-500/70',
    ring: 'shadow-glow-mana',
    text: (e) => `Claimed: ${e.label} (-${e.cost} coins)`,
  },
  insufficient: {
    icon: '⚠️',
    border: 'border-red-500/70',
    ring: '',
    text: (e) => `Not enough coins — need ${e.needed} more for ${e.label}`,
  },
};

export default function Toast({ event }) {
  const style = STYLES[event.type];
  if (!style) return null;
  const isError = event.type === 'insufficient';

  return (
    <div className="pointer-events-none fixed inset-x-0 top-20 z-[60] flex justify-center px-4">
      <div
        key={event.id}
        className={`pointer-events-auto flex items-center gap-2.5 rounded-xl border bg-ink-800/95 px-4 py-3 font-body text-sm font-semibold text-parchment-100 backdrop-blur ${style.border} ${style.ring} ${
          isError ? 'animate-shake' : 'animate-slideDown'
        }`}
      >
        <span className="text-lg" aria-hidden>
          {style.icon}
        </span>
        <span>{style.text(event)}</span>
      </div>
    </div>
  );
}
