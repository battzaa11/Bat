const TABS = [
  { id: 'shelf', label: 'Shelf', icon: '📚' },
  { id: 'cards', label: 'Cards', icon: '🗂️' },
  { id: 'log', label: 'Log', icon: '📖' },
];

export default function NavBar({ tab, setTab }) {
  return (
    <nav className="fixed inset-x-0 bottom-0 z-40 border-t border-sepia-700/30 bg-paper-100/95 backdrop-blur">
      <div
        className="mx-auto flex max-w-2xl justify-around px-2 py-2"
        style={{ paddingBottom: 'calc(0.5rem + env(safe-area-inset-bottom))' }}
      >
        {TABS.map((t) => {
          const active = tab === t.id;
          return (
            <button
              key={t.id}
              onClick={() => setTab(t.id)}
              className={`flex flex-1 flex-col items-center gap-0.5 rounded-lg px-2 py-1.5 font-display text-[11px] font-semibold transition-colors ${
                active ? 'text-rule' : 'text-sepia-500/70 hover:text-ink-700'
              }`}
            >
              <span className="text-xl" aria-hidden>
                {t.icon}
              </span>
              {t.label}
            </button>
          );
        })}
      </div>
    </nav>
  );
}
