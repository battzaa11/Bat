import { STATUS } from '../constants';
import { todayStr } from '../utils/dates';

function uid() {
  if (typeof crypto !== 'undefined' && crypto.randomUUID) return crypto.randomUUID();
  return `id-${Date.now()}-${Math.random().toString(16).slice(2)}`;
}

export function createInitialState(loaded) {
  const base = { books: [], cards: [] };
  return loaded ? { ...base, ...loaded } : base;
}

export function libraryReducer(state, action) {
  switch (action.type) {
    case 'ADD_BOOK': {
      const book = {
        id: uid(),
        title: action.book.title,
        author: action.book.author || '',
        pages: action.book.pages ? Number(action.book.pages) : null,
        status: action.book.status || STATUS.WANT,
        dateStarted: action.book.status === STATUS.READING ? todayStr() : null,
        dateFinished: null,
        rating: null,
        oneLineTake: '',
        isFavorite: false,
        rereads: [],
      };
      return { ...state, books: [book, ...state.books] };
    }

    case 'UPDATE_BOOK':
      return {
        ...state,
        books: state.books.map((b) => (b.id === action.id ? { ...b, ...action.patch } : b)),
      };

    case 'DELETE_BOOK':
      return {
        ...state,
        books: state.books.filter((b) => b.id !== action.id),
        cards: state.cards.filter((c) => c.bookId !== action.id),
      };

    case 'START_BOOK':
      return {
        ...state,
        books: state.books.map((b) =>
          b.id === action.id ? { ...b, status: STATUS.READING, dateStarted: b.dateStarted || todayStr() } : b
        ),
      };

    case 'FINISH_BOOK':
      return {
        ...state,
        books: state.books.map((b) =>
          b.id === action.id
            ? {
                ...b,
                status: STATUS.FINISHED,
                dateStarted: b.dateStarted || action.dateFinished || todayStr(),
                dateFinished: action.dateFinished || todayStr(),
                rating: action.rating ?? b.rating,
                oneLineTake: action.oneLineTake ?? b.oneLineTake,
              }
            : b
        ),
      };

    case 'TOGGLE_FAVORITE':
      return {
        ...state,
        books: state.books.map((b) => (b.id === action.id ? { ...b, isFavorite: !b.isFavorite } : b)),
      };

    case 'LOG_REREAD':
      return {
        ...state,
        books: state.books.map((b) =>
          b.id === action.id
            ? { ...b, rereads: [...b.rereads, { date: action.date || todayStr(), note: action.note || '' }] }
            : b
        ),
      };

    case 'ADD_CARD': {
      const card = {
        id: uid(),
        bookId: action.card.bookId,
        text: action.card.text,
        pageNumber: action.card.pageNumber || null,
        themes: action.card.themes || [],
        dateAdded: todayStr(),
      };
      return { ...state, cards: [card, ...state.cards] };
    }

    case 'UPDATE_CARD':
      return {
        ...state,
        cards: state.cards.map((c) => (c.id === action.id ? { ...c, ...action.patch } : c)),
      };

    case 'DELETE_CARD':
      return { ...state, cards: state.cards.filter((c) => c.id !== action.id) };

    default:
      return state;
  }
}
