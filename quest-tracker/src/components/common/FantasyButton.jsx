const VARIANTS = {
  gold: 'bg-gradient-to-b from-gold-300 to-gold-600 text-ink-900 border-gold-700/60 hover:shadow-glow',
  arcane: 'bg-gradient-to-b from-arcane-300 to-arcane-700 text-white border-arcane-700/60 hover:shadow-glow-arcane',
  ember: 'bg-gradient-to-b from-ember-500 to-ember-600 text-white border-ember-600/60 hover:shadow-glow-ember',
  ghost: 'bg-ink-700/60 text-parchment-300 border-arcane-500/30 hover:border-gold-500/60',
};

export default function FantasyButton({
  children,
  variant = 'gold',
  className = '',
  as: Tag = 'button',
  disabled = false,
  ...rest
}) {
  return (
    <Tag
      disabled={disabled}
      className={`inline-flex items-center justify-center gap-2 rounded-xl border px-4 py-2.5 font-fantasy text-sm font-semibold tracking-wide transition-all duration-150 active:scale-95 disabled:cursor-not-allowed disabled:opacity-50 disabled:hover:shadow-none ${VARIANTS[variant]} ${className}`}
      {...rest}
    >
      {children}
    </Tag>
  );
}
