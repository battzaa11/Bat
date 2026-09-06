import { useLibrary } from '../../context/LibraryContext';
import { yearlyStats } from '../../utils/stats';

export default function Header() {
  const { state } = useLibrary();
  const thisYear = new Date().getFullYear();
  const stats = yearlyStats(state.books);
  const current = stats.find((s) => s.year === thisYear);

  return (
    <header className="sticky top-0 z-30 border-b border-sepia-700/30 bg-paper-100/95 backdrop-blur">
      <div className="mx-auto flex max-w-2xl items-center justify-between px-4 py-3">
        <div>
          <h1 className="font-display text-lg font-bold text-ink-900">Commonplace</h1>
          <p className="text-[11px] uppercase tracking-widest text-sepia-500">A reader's ledger</p>
        </div>
        <div className="text-right text-xs text-ink-700">
          <p className="font-semibold text-ink-900">
            {current ? current.count : 0} read in {thisYear}
          </p>
          <p>{state.cards.length} cards filed</p>
        </div>
      </div>
    </header>
  );
}
