export default function ProgressBar({ pct, className = '', colorClass = 'from-arcane-300 to-arcane-500' }) {
  return (
    <div className={`h-2.5 w-full overflow-hidden rounded-full bg-ink-900/70 border border-arcane-500/30 ${className}`}>
      <div
        className={`h-full rounded-full bg-gradient-to-r ${colorClass} transition-all duration-500 ease-out`}
        style={{ width: `${Math.max(0, Math.min(100, pct))}%` }}
      />
    </div>
  );
}
