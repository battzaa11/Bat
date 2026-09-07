import { useState } from 'react';
import { useLibrary } from '../../context/LibraryContext';
import { SUGGESTED_THEMES } from '../../constants';
import Modal from '../common/Modal';
import Card from '../common/Card';
import Button from '../common/Button';
import TagPill from '../common/TagPill';

export default function CardForm({ open, onClose, bookId = null }) {
  const { state, dispatch } = useLibrary();
  const [selectedBookId, setSelectedBookId] = useState(bookId || '');
  const [text, setText] = useState('');
  const [pageNumber, setPageNumber] = useState('');
  const [themes, setThemes] = useState([]);
  const [themeInput, setThemeInput] = useState('');

  function reset() {
    setText('');
    setPageNumber('');
    setThemes([]);
    setThemeInput('');
    if (!bookId) setSelectedBookId('');
  }

  function addTheme(raw) {
    const t = raw.trim();
    if (!t || themes.includes(t)) return;
    setThemes([...themes, t]);
    setThemeInput('');
  }

  function handleThemeKeyDown(e) {
    if (e.key === 'Enter' || e.key === ',') {
      e.preventDefault();
      addTheme(themeInput);
    }
  }

  function handleSubmit(e) {
    e.preventDefault();
    const finalBookId = bookId || selectedBookId;
    if (!text.trim() || !finalBookId) return;
    dispatch({
      type: 'ADD_CARD',
      card: { bookId: finalBookId, text: text.trim(), pageNumber: pageNumber || null, themes },
    });
    reset();
    onClose();
  }

  return (
    <Modal open={open} onClose={onClose}>
      <Card className="p-5">
        <h3 className="mb-4 font-display text-base font-bold text-ink-900">New Commonplace Card</h3>
        <form onSubmit={handleSubmit} className="space-y-3">
          {!bookId && (
            <div>
              <label className="mb-1 block text-xs font-semibold text-sepia-500">Book</label>
              <select
                value={selectedBookId}
                onChange={(e) => setSelectedBookId(e.target.value)}
                required
                className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
              >
                <option value="" disabled>
                  Choose a book…
                </option>
                {state.books.map((b) => (
                  <option key={b.id} value={b.id}>
                    {b.title}
                  </option>
                ))}
              </select>
            </div>
          )}
          <div>
            <label className="mb-1 block text-xs font-semibold text-sepia-500">Passage / idea</label>
            <textarea
              autoFocus
              value={text}
              onChange={(e) => setText(e.target.value)}
              rows={4}
              required
              className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
            />
          </div>
          <div>
            <label className="mb-1 block text-xs font-semibold text-sepia-500">Page (optional)</label>
            <input
              type="number"
              min="0"
              value={pageNumber}
              onChange={(e) => setPageNumber(e.target.value)}
              className="w-32 rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
            />
          </div>
          <div>
            <label className="mb-1 block text-xs font-semibold text-sepia-500">Themes</label>
            <div className="mb-2 flex flex-wrap gap-1.5">
              {themes.map((t) => (
                <TagPill key={t} label={t} removable onRemove={() => setThemes(themes.filter((x) => x !== t))} />
              ))}
            </div>
            <input
              value={themeInput}
              onChange={(e) => setThemeInput(e.target.value)}
              onKeyDown={handleThemeKeyDown}
              onBlur={() => themeInput && addTheme(themeInput)}
              placeholder="Type a theme, press Enter"
              list="theme-suggestions"
              className="w-full rounded-xl border border-sepia-700/30 bg-paper-50 px-3 py-2 text-sm text-ink-900 focus:outline-none focus:ring-2 focus:ring-rule/30 focus:border-rule"
            />
            <datalist id="theme-suggestions">
              {SUGGESTED_THEMES.map((t) => (
                <option key={t} value={t} />
              ))}
            </datalist>
          </div>
          <div className="flex justify-end gap-2 pt-2">
            <Button type="button" variant="outline" onClick={onClose}>
              Cancel
            </Button>
            <Button type="submit">Save Card</Button>
          </div>
        </form>
      </Card>
    </Modal>
  );
}
