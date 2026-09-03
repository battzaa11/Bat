import { STORAGE_KEY } from '../constants';

export function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return null;
    return JSON.parse(raw);
  } catch {
    return null;
  }
}

export function saveState(state) {
  try {
    // `events` is an ephemeral UI queue (toasts/modals) and shouldn't survive a reload.
    const { events, ...persisted } = state;
    localStorage.setItem(STORAGE_KEY, JSON.stringify(persisted));
  } catch {
    // localStorage unavailable or full — progress just won't persist this session.
  }
}
