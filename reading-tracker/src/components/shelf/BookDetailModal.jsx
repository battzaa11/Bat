import { useState } from 'react';
import { useLibrary } from '../../context/LibraryContext';
import { STATUS } from '../../constants';
import { formatDisplayDate, todayStr } from '../../utils/dates';
import Modal from '../common/Modal';
import Card from '../common/Card';
import Button from '../common/Button';
import StarRating from '../common/StarRating';
import ConfirmDialog from '../common/ConfirmDialog';
import CardForm from '../cards/CardForm';
import CommonplaceCard from '../cards/CommonplaceCard';

export default function BookDetailModal({ bookId, onClose }) {
  const { state, dispatch } = useLibrary();
  const [confirmDelete, setConfirmDelete] = useState(false);
  const [finishing, setFinishing] = useState(false);
  const [rating, setRating] = useState(0);
  const [take, setTake] = useState('');
  const [addCardOpen, setAddCardOpen] = useState(false);
  const [logging, setLogging] = useState(false);
  const [rereadNote, setRereadNote] = useState('');

  const book = state.books.find((b) => b.id === bookId);
  if (!book) return null;

  const cards = state.cards.filter((c) => c.bookId === book.id);

  function startFinish() {
    setRating(book.rating || 0);
    setTake(book.oneLineTake || '');
    setFinishing(true);
  }

  function confirmFinish() {
    dispatch({
      type: 'FINISH_BOOK',
      id: book.id,
      rating: rating || null,
      oneLineTake: take.trim(),
      dateFinished: todayStr(),
    });
    setFinishing(false);
  }

  function saveReread() {
    dispatch({ type: 'LOG_REREAD', id: book.id, date: todayStr(), note: rereadNote.trim() });
    setRereadNote('');
    setLogging(false);
  }

  return (
    <Modal open={!!bookId} onClose={onClose} maxWidth="max-w-lg">
      <Card className="p-5">
        <div className="flex items-start justify-between gap-2">
          <div>
            <h3 className="font-display text-lg font-bold text-ink-900">{book.title}</h3>
            {book.author && <p className="text-sm text-sepia-500">{book.author}</p>}
          </div>
          <button
            onClick={() => dispatch({ type: 'TOGGLE_FAVORITE', id: book.id })}
            className={`text-2xl ${book.isFavorite ? 'text-amber-500' : 'text-paper-700'}`}
            title="Toggle favorite"
          >
            ★
          </button>
        </div>

        <div className="mt-3 flex flex-wrap gap-x-4 gap-y-1 text-xs text-sepia-500">
          {book.pages ? <span>{book.pages} pages</span> : null}
          {book.dateStarted && <span>Started {formatDisplayDate(book.dateStarted)}</span>}
          {book.dateFinished && <span>Finished {formatDisplayDate(book.dateFinished)}</span>}
        </div>

        {book.status === STATUS.FINISHED && (book.rating || book.oneLineTake) ? (
          <div className="mt-3 space-y-1">
            {book.rating ? <StarRating value={book.rating} readOnly /> : null}
            {book.oneLineTake && <p className="text-sm italic text-ink-700">"{book.oneLineTake}"</p>}
          </div>
        ) : null}

        <div className="mt-4 flex flex-wrap gap-2">
          {book.status === STATUS.WANT && (
            <Button variant="outline" onClick={() => dispatch({ type: 'START_BOOK', id: book.id })}>
              Start Reading
            </Button>
          )}
          {book.status !== STATUS.FINISHED && <Button onClick={startFinish}>Mark Finished</Button>}
          {book.status === STATUS.FINISHED && (
            <Button variant="outline" onClick={() => setLogging(true)}>
              Log a Reread
            </Button>
          )}
          <Button variant="danger" onClick={() => setConfirmDelete(true)}>
            Delete
          </Button>
        </div>

        {finishing && (
          <div className="mt-4 space-y-2 border-t border-sepia-700/20 pt-4">
            <label className="block text-xs font-semibold text-sepia-500">Rating</label>
            <StarRating value={rating} onChange={setRating} />
            <label className="block text-xs font-semibold text-sepia-500">One-line take</label>
            <input
              value={take}
              onChange={(e) => setTake(e.target.value)}
              placeholder="What's the one thing worth remembering?"
              className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
            />
            <div className="flex justify-end gap-2">
              <Button variant="outline" onClick={() => setFinishing(false)}>
                Cancel
              </Button>
              <Button onClick={confirmFinish}>Save</Button>
            </div>
          </div>
        )}

        {logging && (
          <div className="mt-4 space-y-2 border-t border-sepia-700/20 pt-4">
            <label className="block text-xs font-semibold text-sepia-500">Reread note (optional)</label>
            <input
              value={rereadNote}
              onChange={(e) => setRereadNote(e.target.value)}
              className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
            />
            <div className="flex justify-end gap-2">
              <Button variant="outline" onClick={() => setLogging(false)}>
                Cancel
              </Button>
              <Button onClick={saveReread}>Save</Button>
            </div>
          </div>
        )}

        {book.rereads.length > 0 && (
          <div className="mt-4 border-t border-sepia-700/20 pt-3">
            <p className="mb-1 text-xs font-semibold text-sepia-500">Reread history</p>
            <ul className="space-y-1 text-xs text-ink-700">
              {book.rereads.map((r, i) => (
                <li key={i}>
                  {formatDisplayDate(r.date)}
                  {r.note ? ` — ${r.note}` : ''}
                </li>
              ))}
            </ul>
          </div>
        )}

        <div className="mt-5 border-t border-sepia-700/20 pt-4">
          <div className="mb-2 flex items-center justify-between">
            <p className="text-xs font-semibold uppercase tracking-widest text-sepia-500">Commonplace Cards</p>
            <Button variant="outline" className="!px-2 !py-1 !text-xs" onClick={() => setAddCardOpen(true)}>
              + Card
            </Button>
          </div>
          {cards.length === 0 ? (
            <p className="text-xs text-sepia-500">No cards captured from this book yet.</p>
          ) : (
            <div className="space-y-2">
              {cards.map((c) => (
                <CommonplaceCard key={c.id} card={c} showBook={false} />
              ))}
            </div>
          )}
        </div>
      </Card>

      <CardForm open={addCardOpen} onClose={() => setAddCardOpen(false)} bookId={book.id} />
      <ConfirmDialog
        open={confirmDelete}
        title="Delete this book?"
        message="This also removes any commonplace cards captured from it."
        onCancel={() => setConfirmDelete(false)}
        onConfirm={() => {
          dispatch({ type: 'DELETE_BOOK', id: book.id });
          setConfirmDelete(false);
          onClose();
        }}
      />
    </Modal>
  );
}
