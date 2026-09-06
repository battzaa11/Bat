import { useState } from 'react';
import { useLibrary } from '../../context/LibraryContext';
import { STATUS, STATUS_LABELS } from '../../constants';
import Button from '../common/Button';
import EmptyState from '../common/EmptyState';
import BookRow from './BookRow';
import AddBookModal from './AddBookModal';

export default function ShelfPage({ onSelectBook }) {
  const { state } = useLibrary();
  const [addOpen, setAddOpen] = useState(false);

  const reading = state.books.filter((b) => b.status === STATUS.READING);
  const want = state.books.filter((b) => b.status === STATUS.WANT);

  return (
    <div className="space-y-6">
      <Button onClick={() => setAddOpen(true)} className="w-full">
        + Add a Book
      </Button>

      <section>
        <h2 className="mb-2 font-display text-xs font-bold uppercase tracking-widest text-sepia-500">
          {STATUS_LABELS[STATUS.READING]}
        </h2>
        {reading.length === 0 ? (
          <EmptyState icon="📖" title="Nothing on the nightstand" hint="Add a book you're currently reading." />
        ) : (
          <div className="space-y-2">
            {reading.map((b) => (
              <BookRow key={b.id} book={b} onClick={() => onSelectBook(b.id)} />
            ))}
          </div>
        )}
      </section>

      <section>
        <h2 className="mb-2 font-display text-xs font-bold uppercase tracking-widest text-sepia-500">
          {STATUS_LABELS[STATUS.WANT]}
        </h2>
        {want.length === 0 ? (
          <EmptyState icon="📚" title="Your queue is empty" hint="Stack up what you want to read next." />
        ) : (
          <div className="space-y-2">
            {want.map((b) => (
              <BookRow key={b.id} book={b} onClick={() => onSelectBook(b.id)} />
            ))}
          </div>
        )}
      </section>

      <AddBookModal open={addOpen} onClose={() => setAddOpen(false)} />
    </div>
  );
}
