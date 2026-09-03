export default function CoinBadge({ amount, size = 'md', className = '' }) {
  const sizes = {
    sm: 'text-xs px-2 py-0.5 gap-1',
    md: 'text-sm px-3 py-1 gap-1.5',
    lg: 'text-lg px-4 py-1.5 gap-2',
  };
  return (
    <span
      className={`inline-flex items-center rounded-full border border-gold-700/60 bg-gradient-to-b from-gold-300 to-gold-600 font-fantasy font-bold text-ink-900 shadow-glow-sm ${sizes[size]} ${className}`}
    >
      <span aria-hidden>{'\u{1FA99}'}</span>
      <span>{amount.toLocaleString()}</span>
    </span>
  );
}
