import FantasyCard from '../common/FantasyCard';
import LogActivityForm from './LogActivityForm';
import ActivityManagerList from './ActivityManagerList';

export default function ActivitiesPage() {
  return (
    <div className="space-y-4">
      <FantasyCard className="p-5">
        <h3 className="mb-3 font-fantasy text-sm font-bold uppercase tracking-wide text-ink-900">Log a Quest</h3>
        <LogActivityForm embedded />
      </FantasyCard>
      <ActivityManagerList />
    </div>
  );
}
