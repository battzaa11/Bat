import Modal from './Modal';
import FantasyCard from './FantasyCard';
import FantasyButton from './FantasyButton';
import { avatarForLevel } from '../../utils/game';

const CONFETTI = ['🎉', '⭐', '✨', '🏆', '💫', '⚔️', '🛡️'];

export default function LevelUpModal({ level, onClose }) {
  const stage = avatarForLevel(level);

  return (
    <Modal open onClose={onClose} maxWidth="max-w-sm">
      <FantasyCard className="relative overflow-hidden p-8 text-center" glow>
        <div className="pointer-events-none absolute inset-0">
          {CONFETTI.map((c, i) => (
            <span
              key={i}
              className="absolute top-0 animate-confetti text-xl"
              style={{
                left: `${(i + 1) * (100 / (CONFETTI.length + 1))}%`,
                animationDelay: `${i * 0.12}s`,
              }}
              aria-hidden
            >
              {c}
            </span>
          ))}
        </div>

        <p className="font-fantasy text-xs font-bold uppercase tracking-[0.3em] text-arcane-700">Level Up!</p>
        <div className="mx-auto mt-4 flex h-24 w-24 animate-burst items-center justify-center rounded-full border-4 border-gold-500 bg-gradient-to-b from-white/60 to-gold-300/40 text-5xl shadow-glow">
          {stage.emoji}
        </div>
        <h2 className="mt-4 font-fantasy text-3xl font-extrabold text-ink-900">Level {level}</h2>
        <p className="mt-1 font-fantasy text-sm font-semibold text-gold-700">{stage.title}</p>
        <p className="mt-3 text-sm text-ink-700">
          Your deeds echo across the realm. Keep questing to grow stronger!
        </p>
        <FantasyButton className="mt-6 w-full" onClick={onClose}>
          Continue
        </FantasyButton>
      </FantasyCard>
    </Modal>
  );
}
