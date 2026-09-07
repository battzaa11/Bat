import Card from '../common/Card';

export default function RereadDue({ books, onSelectBook }) {
  if (books.length === 0) return null;
  return (
    <section>
      <h2 className="mb-2 font-display text-xs font-bold uppercase tracking-widest text-amber-600">Due for a Reread</h2>
      <div className="space-y-2">
        {books.map((b) => (
          <Card
            key={b.id}
            as="button"
            onClick={() => onSelectBook(b.id)}
            className="flex w-full items-center justify-between px-4 py-3 text-left"
          >
            <span className="font-display text-sm font-semibold text-ink-900">{b.title}</span>
            <span className="text-xs text-sepia-500">★ favorite</span>
          </Card>
        ))}
      </div>
    </section>
  );
}
