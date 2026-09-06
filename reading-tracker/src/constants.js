export const STORAGE_KEY = 'reading-tracker-state-v1';

// A favorite book with no reread logged in this many months surfaces under
// "Due for a Reread" in the Log tab.
export const REREAD_DUE_MONTHS = 12;

export const STATUS = {
  WANT: 'want-to-read',
  READING: 'reading',
  FINISHED: 'finished',
};

export const STATUS_LABELS = {
  [STATUS.WANT]: 'Want to Read',
  [STATUS.READING]: 'Currently Reading',
  [STATUS.FINISHED]: 'Finished',
};

// Starter themes offered as autocomplete suggestions when tagging a card —
// Ryan Holiday's own commonplace-box categories. The actual filter chips in
// the Card Catalog are derived from whatever themes you've actually used.
export const SUGGESTED_THEMES = [
  'Ego',
  'Discipline',
  'Death',
  'Fear',
  'Failure',
  'Success',
  'Stoicism',
  'War',
  'Leadership',
  'Writing',
  'Patience',
  'Courage',
  'Virtue',
  'Habit',
];
