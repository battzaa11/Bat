import Card from '../common/Card';

export default function BookRow({ book, onClick }) {
  return (
    <Card as="button" onClick={onClick} className="flex w-full items-center justify-between gap-3 px-4 py-3 text-left">
      <div className="min-w-0">
        <p className="truncate font-display text-sm font-semibold text-ink-900">
          {book.title} {book.isFavorite && <span className="text-amber-500" title="Favorite">★</span>}
        </p>
        {book.author && <p className="truncate text-xs text-sepia-500">{book.author}</p>}
      </div>
      {book.pages ? <span className="shrink-0 text-xs text-sepia-500">{book.pages}p</span> : null}
    </Card>
  );
}
