import { useState } from 'react';
import { useLibrary } from '../../context/LibraryContext';
import { STATUS, STATUS_LABELS } from '../../constants';
import Modal from '../common/Modal';
import Card from '../common/Card';
import Button from '../common/Button';

export default function AddBookModal({ open, onClose }) {
  const { dispatch } = useLibrary();
  const [title, setTitle] = useState('');
  const [author, setAuthor] = useState('');
  const [pages, setPages] = useState('');
  const [status, setStatus] = useState(STATUS.WANT);

  function reset() {
    setTitle('');
    setAuthor('');
    setPages('');
    setStatus(STATUS.WANT);
  }

  function handleSubmit(e) {
    e.preventDefault();
    if (!title.trim()) return;
    dispatch({ type: 'ADD_BOOK', book: { title: title.trim(), author: author.trim(), pages, status } });
    reset();
    onClose();
  }

  return (
    <Modal open={open} onClose={onClose}>
      <Card className="p-5">
        <h3 className="mb-4 font-display text-base font-bold text-ink-900">Add a Book</h3>
        <form onSubmit={handleSubmit} className="space-y-3">
          <div>
            <label className="mb-1 block text-xs font-semibold text-sepia-500">Title</label>
            <input
              autoFocus
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
              required
            />
          </div>
          <div>
            <label className="mb-1 block text-xs font-semibold text-sepia-500">Author</label>
            <input
              value={author}
              onChange={(e) => setAuthor(e.target.value)}
              className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
            />
          </div>
          <div className="flex gap-3">
            <div className="flex-1">
              <label className="mb-1 block text-xs font-semibold text-sepia-500">Pages</label>
              <input
                type="number"
                min="0"
                value={pages}
                onChange={(e) => setPages(e.target.value)}
                className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
              />
            </div>
            <div className="flex-1">
              <label className="mb-1 block text-xs font-semibold text-sepia-500">Status</label>
              <select
                value={status}
                onChange={(e) => setStatus(e.target.value)}
                className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
              >
                {[STATUS.WANT, STATUS.READING].map((s) => (
                  <option key={s} value={s}>
                    {STATUS_LABELS[s]}
                  </option>
                ))}
              </select>
            </div>
          </div>
          <div className="flex justify-end gap-2 pt-2">
            <Button type="button" variant="outline" onClick={onClose}>
              Cancel
            </Button>
            <Button type="submit">Add</Button>
          </div>
        </form>
      </Card>
    </Modal>
  );
}
