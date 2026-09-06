import { useLibrary } from '../../context/LibraryContext';
import { formatDisplayDate } from '../../utils/dates';
import Card from '../common/Card';
import TagPill from '../common/TagPill';

export default function CommonplaceCard({ card, showBook = true }) {
  const { state } = useLibrary();
  const book = showBook ? state.books.find((b) => b.id === card.bookId) : null;

  return (
    <Card className="p-4">
      <p className="text-sm leading-relaxed text-ink-900">"{card.text}"</p>
      <div className="mt-2 flex flex-wrap items-center gap-2 text-xs text-sepia-500">
        {book && <span className="font-semibold text-ink-700">{book.title}</span>}
        {card.pageNumber ? <span>p.{card.pageNumber}</span> : null}
        <span>{formatDisplayDate(card.dateAdded)}</span>
      </div>
      {card.themes?.length > 0 && (
        <div className="mt-2 flex flex-wrap gap-1.5">
          {card.themes.map((t) => (
            <TagPill key={t} label={t} />
          ))}
        </div>
      )}
    </Card>
  );
}
