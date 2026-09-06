import { useState } from 'react';
import { LibraryProvider } from './context/LibraryContext';
import Header from './components/layout/Header';
import NavBar from './components/layout/NavBar';
import ShelfPage from './components/shelf/ShelfPage';
import BookDetailModal from './components/shelf/BookDetailModal';
import CardCatalogPage from './components/cards/CardCatalogPage';
import ReadingLogPage from './components/log/ReadingLogPage';

const PAGES = {
  shelf: ShelfPage,
  cards: CardCatalogPage,
  log: ReadingLogPage,
};

export default function App() {
  const [tab, setTab] = useState('shelf');
  const [selectedBookId, setSelectedBookId] = useState(null);
  const Page = PAGES[tab];

  return (
    <LibraryProvider>
      <div className="min-h-screen pb-24">
        <Header />
        <main className="mx-auto max-w-2xl px-4 py-4">
          <Page onSelectBook={setSelectedBookId} />
        </main>
        <NavBar tab={tab} setTab={setTab} />
        <BookDetailModal bookId={selectedBookId} onClose={() => setSelectedBookId(null)} />
      </div>
    </LibraryProvider>
  );
}
