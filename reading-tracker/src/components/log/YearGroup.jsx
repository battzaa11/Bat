import { formatDisplayDate } from '../../utils/dates';
import Card from '../common/Card';
import StarRating from '../common/StarRating';

export default function YearGroup({ yearStat, onSelectBook }) {
  const { year, count, totalPages, avgRating, books } = yearStat;
  const sorted = [...books].sort((a, b) => (b.dateFinished || '').localeCompare(a.dateFinished || ''));

  return (
    <section>
      <div className="mb-2 flex items-baseline justify-between">
        <h2 className="font-display text-lg font-bold text-ink-900">{year}</h2>
        <p className="text-xs text-sepia-500">
          {count} book{count === 1 ? '' : 's'} · {totalPages.toLocaleString()} pages
          {avgRating ? ` · avg ${avgRating.toFixed(1)}★` : ''}
        </p>
      </div>
      <div className="space-y-2">
        {sorted.map((b) => (
          <Card key={b.id} as="button" onClick={() => onSelectBook(b.id)} className="w-full px-4 py-3 text-left">
            <div className="flex items-center justify-between gap-2">
              <div className="min-w-0">
                <p className="truncate font-display text-sm font-semibold text-ink-900">
                  {b.title} {b.isFavorite && <span className="text-amber-500" title="Favorite">★</span>}
                </p>
                <p className="truncate text-xs text-sepia-500">
                  {formatDisplayDate(b.dateFinished)}
                  {b.oneLineTake ? ` — "${b.oneLineTake}"` : ''}
                </p>
              </div>
              {b.rating ? <StarRating value={b.rating} readOnly /> : null}
            </div>
          </Card>
        ))}
      </div>
    </section>
  );
}
