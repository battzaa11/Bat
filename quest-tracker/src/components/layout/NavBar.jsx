const TABS = [
  { id: 'dashboard', label: 'Home', icon: '🏰' },
  { id: 'activities', label: 'Quests', icon: '⚔️' },
  { id: 'shop', label: 'Shop', icon: '🛒' },
  { id: 'history', label: 'Chronicle', icon: '📜' },
];

export default function NavBar({ tab, setTab }) {
  return (
    <nav className="fixed inset-x-0 bottom-0 z-40 border-t border-arcane-500/30 bg-ink-800/95 backdrop-blur">
      <div className="mx-auto flex max-w-3xl justify-around px-2 py-2" style={{ paddingBottom: 'calc(0.5rem + env(safe-area-inset-bottom))' }}>
        {TABS.map((t) => {
          const active = tab === t.id;
          return (
            <button
              key={t.id}
              onClick={() => setTab(t.id)}
              className={`flex flex-1 flex-col items-center gap-0.5 rounded-lg px-2 py-1.5 font-fantasy text-[11px] font-semibold transition-colors ${
                active ? 'text-gold-300' : 'text-parchment-500/60 hover:text-parchment-300'
              }`}
            >
              <span className={`text-xl ${active ? 'drop-shadow-[0_0_6px_rgba(232,182,74,0.8)]' : ''}`} aria-hidden>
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
