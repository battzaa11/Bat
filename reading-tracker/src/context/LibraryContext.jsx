import { createContext, useContext, useEffect, useReducer } from 'react';
import { loadState, saveState } from '../utils/storage';
import { libraryReducer, createInitialState } from './libraryReducer';

const LibraryContext = createContext(null);

export function LibraryProvider({ children }) {
  const [state, dispatch] = useReducer(libraryReducer, undefined, () => createInitialState(loadState()));

  useEffect(() => {
    saveState(state);
  }, [state]);

  return <LibraryContext.Provider value={{ state, dispatch }}>{children}</LibraryContext.Provider>;
}

export function useLibrary() {
  const ctx = useContext(LibraryContext);
  if (!ctx) throw new Error('useLibrary must be used within a LibraryProvider');
  return ctx;
}
