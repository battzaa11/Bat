export default function EmptyState({ icon = '📖', title, hint }) {
  return (
    <div className="rounded-2xl border border-dashed border-sepia-700/30 px-6 py-10 text-center">
      <div className="text-3xl" aria-hidden>
        {icon}
      </div>
      <p className="mt-2 font-display text-sm font-semibold text-ink-900">{title}</p>
      {hint && <p className="mt-1 text-xs text-sepia-500">{hint}</p>}
    </div>
  );
}
