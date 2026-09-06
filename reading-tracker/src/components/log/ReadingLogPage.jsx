import { useMemo } from 'react';
import { useLibrary } from '../../context/LibraryContext';
import { REREAD_DUE_MONTHS } from '../../constants';
import { yearlyStats, rereadDue } from '../../utils/stats';
import EmptyState from '../common/EmptyState';
import YearGroup from './YearGroup';
import RereadDue from './RereadDue';

export default function ReadingLogPage({ onSelectBook }) {
  const { state } = useLibrary();
  const stats = useMemo(() => yearlyStats(state.books), [state.books]);
  const due = useMemo(() => rereadDue(state.books, REREAD_DUE_MONTHS), [state.books]);

  return (
    <div className="space-y-6">
      <RereadDue books={due} onSelectBook={onSelectBook} />

      {stats.length === 0 ? (
        <EmptyState icon="📖" title="Nothing finished yet" hint="Books you mark finished show up here, grouped by year." />
      ) : (
        stats.map((yearStat) => <YearGroup key={yearStat.year} yearStat={yearStat} onSelectBook={onSelectBook} />)
      )}
    </div>
  );
}
