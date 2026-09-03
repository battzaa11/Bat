import { useGame } from '../../context/GameContext';
import { levelProgress, avatarForLevel } from '../../utils/game';
import ProgressBar from '../common/ProgressBar';
import CoinBadge from '../common/CoinBadge';

export default function TopHUD() {
  const { state } = useGame();
  const { level, intoLevel, needed, pct } = levelProgress(state.lifetimeCoins);
  const stage = avatarForLevel(level);

  return (
    <header className="sticky top-0 z-30 border-b border-arcane-500/30 bg-ink-800/90 backdrop-blur">
      <div className="mx-auto flex max-w-3xl items-center gap-3 px-4 py-3">
        <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-full border-2 border-gold-500 bg-gradient-to-b from-arcane-300/30 to-arcane-700/40 text-2xl shadow-glow-sm">
          {stage.emoji}
        </div>
        <div className="min-w-0 flex-1">
          <div className="flex items-center justify-between gap-2">
            <span className="truncate font-fantasy text-sm font-bold text-gold-300">
              Lv.{level} {stage.title}
            </span>
            <span className="shrink-0 text-[11px] font-semibold text-parchment-500/70">
              {intoLevel}/{needed} XP
            </span>
          </div>
          <ProgressBar pct={pct} className="mt-1" />
        </div>
        <CoinBadge amount={state.coins} className="shrink-0" />
      </div>
    </header>
  );
}
