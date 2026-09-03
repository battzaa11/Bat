import { useEffect } from 'react';
import { useGame } from '../../context/GameContext';
import Toast from './Toast';
import LevelUpModal from './LevelUpModal';

export default function EventWatcher() {
  const { state, dispatch } = useGame();
  const current = state.events[0];

  useEffect(() => {
    if (!current || current.type === 'levelup') return undefined;
    const delay = current.type === 'insufficient' ? 2400 : current.type === 'streak' ? 2200 : 1700;
    const t = setTimeout(() => dispatch({ type: 'ACK_EVENT', id: current.id }), delay);
    return () => clearTimeout(t);
  }, [current, dispatch]);

  if (!current) return null;

  if (current.type === 'levelup') {
    return <LevelUpModal level={current.level} onClose={() => dispatch({ type: 'ACK_EVENT', id: current.id })} />;
  }

  return <Toast event={current} />;
}
