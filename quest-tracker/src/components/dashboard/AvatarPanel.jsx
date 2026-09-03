import { useGame } from '../../context/GameContext';
import { levelProgress, avatarForLevel, badgeCountForLevel } from '../../utils/game';
import ProgressBar from '../common/ProgressBar';
import FantasyCard from '../common/FantasyCard';

export default function AvatarPanel() {
  const { state } = useGame();
  const { level, intoLevel, needed, pct } = levelProgress(state.lifetimeCoins);
  const stage = avatarForLevel(level);
  const badges = badgeCountForLevel(level);

  return (
    <FantasyCard className="flex items-center gap-4 p-5" glow>
      <div className="relative flex h-20 w-20 shrink-0 items-center justify-center rounded-full border-4 border-gold-500 bg-gradient-to-b from-arcane-300/40 to-arcane-700/50 text-4xl shadow-glow">
        {stage.emoji}
        {badges > 0 && (
          <span className="absolute -bottom-1 -right-1 rounded-full border border-gold-700 bg-gold-300 px-1.5 py-0.5 text-[10px] font-bold text-ink-900">
            {'⭐'.repeat(Math.min(badges, 3))}
          </span>
        )}
      </div>
      <div className="min-w-0 flex-1">
        <p className="font-fantasy text-xl font-extrabold text-ink-900">Level {level}</p>
        <p className="font-fantasy text-sm font-semibold text-gold-700">{stage.title}</p>
        <ProgressBar pct={pct} className="mt-2" colorClass="from-gold-300 to-gold-600" />
        <p className="mt-1 text-[11px] font-semibold text-ink-700">
          {intoLevel}/{needed} XP to next level
        </p>
      </div>
    </FantasyCard>
  );
}
