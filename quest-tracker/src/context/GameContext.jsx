import { createContext, useContext, useEffect, useReducer } from 'react';
import { loadState, saveState } from '../utils/storage';
import { gameReducer, createInitialState } from './gameReducer';

const GameContext = createContext(null);

export function GameProvider({ children }) {
  const [state, dispatch] = useReducer(gameReducer, undefined, () => createInitialState(loadState()));

  useEffect(() => {
    saveState(state);
  }, [state]);

  return <GameContext.Provider value={{ state, dispatch }}>{children}</GameContext.Provider>;
}

export function useGame() {
  const ctx = useContext(GameContext);
  if (!ctx) throw new Error('useGame must be used within a GameProvider');
  return ctx;
}
