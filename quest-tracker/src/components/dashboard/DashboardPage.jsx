import AvatarPanel from './AvatarPanel';
import StreakFlame from './StreakFlame';
import QuickAddGrid from './QuickAddGrid';
import TodayLog from './TodayLog';

export default function DashboardPage() {
  return (
    <div className="space-y-4">
      <AvatarPanel />
      <StreakFlame />
      <QuickAddGrid />
      <TodayLog />
    </div>
  );
}
