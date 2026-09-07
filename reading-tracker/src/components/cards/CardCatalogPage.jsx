import { useMemo, useState } from 'react';
import { useLibrary } from '../../context/LibraryContext';
import Button from '../common/Button';
import EmptyState from '../common/EmptyState';
import CommonplaceCard from './CommonplaceCard';
import CardForm from './CardForm';
import ThemeFilterBar from './ThemeFilterBar';

export default function CardCatalogPage({ onSelectBook }) {
  const { state } = useLibrary();
  const [addOpen, setAddOpen] = useState(false);
  const [themeFilter, setThemeFilter] = useState(null);
  const [bookFilter, setBookFilter] = useState('');
  const [query, setQuery] = useState('');

  const allThemes = useMemo(() => {
    const set = new Set();
    state.cards.forEach((c) => c.themes?.forEach((t) => set.add(t)));
    return [...set].sort();
  }, [state.cards]);

  const filtered = useMemo(() => {
    return state.cards.filter((c) => {
      if (themeFilter && !c.themes?.includes(themeFilter)) return false;
      if (bookFilter && c.bookId !== bookFilter) return false;
      if (query && !c.text.toLowerCase().includes(query.toLowerCase())) return false;
      return true;
    });
  }, [state.cards, themeFilter, bookFilter, query]);

  return (
    <div className="space-y-4">
      <Button className="w-full" onClick={() => setAddOpen(true)}>
        + New Card
      </Button>

      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Search cards…"
        className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
      />

      <select
        value={bookFilter}
        onChange={(e) => setBookFilter(e.target.value)}
        className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
      >
        <option value="">All books</option>
        {state.books.map((b) => (
          <option key={b.id} value={b.id}>
            {b.title}
          </option>
        ))}
      </select>

      <ThemeFilterBar
        themes={allThemes}
        active={themeFilter}
        onToggle={(t) => setThemeFilter(themeFilter === t ? null : t)}
      />

      {filtered.length === 0 ? (
        <EmptyState icon="🗂️" title="No cards yet" hint="Capture the best passages from what you're reading." />
      ) : (
        <div className="space-y-2">
          {filtered.map((c) => (
            <div key={c.id} onClick={() => onSelectBook?.(c.bookId)} className="cursor-pointer">
              <CommonplaceCard card={c} />
            </div>
          ))}
        </div>
      )}

      <CardForm open={addOpen} onClose={() => setAddOpen(false)} />
    </div>
  );
}
