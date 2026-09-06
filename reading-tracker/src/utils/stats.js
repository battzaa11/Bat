import { STATUS } from '../constants';
import { monthsSince, yearOf } from './dates';

export function yearlyStats(books) {
  const finished = books.filter((b) => b.status === STATUS.FINISHED && b.dateFinished);
  const byYear = new Map();
  for (const b of finished) {
    const year = yearOf(b.dateFinished);
    if (!byYear.has(year)) byYear.set(year, []);
    byYear.get(year).push(b);
  }
  return [...byYear.entries()]
    .sort((a, b) => b[0] - a[0])
    .map(([year, list]) => {
      const totalPages = list.reduce((sum, b) => sum + (Number(b.pages) || 0), 0);
      const rated = list.filter((b) => b.rating);
      const avgRating = rated.length ? rated.reduce((s, b) => s + b.rating, 0) / rated.length : null;
      return { year, count: list.length, totalPages, avgRating, books: list };
    });
}

export function rereadDue(books, thresholdMonths) {
  return books.filter((b) => {
    if (!b.isFavorite || b.status !== STATUS.FINISHED) return false;
    const lastDate = b.rereads?.length ? b.rereads[b.rereads.length - 1].date : b.dateFinished;
    return monthsSince(lastDate) >= thresholdMonths;
  });
}
