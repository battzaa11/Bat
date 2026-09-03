import Modal from './Modal';
import FantasyCard from './FantasyCard';
import FantasyButton from './FantasyButton';

export default function ConfirmDialog({ open, title, message, onConfirm, onCancel }) {
  return (
    <Modal open={open} onClose={onCancel}>
      <FantasyCard className="p-6 text-center">
        <h3 className="font-fantasy text-lg font-bold text-ink-900">{title}</h3>
        <p className="mt-2 text-sm text-ink-700">{message}</p>
        <div className="mt-5 flex justify-center gap-3">
          <FantasyButton variant="ghost" className="!text-ink-900 !border-ink-700/30" onClick={onCancel}>
            Cancel
          </FantasyButton>
          <FantasyButton variant="ember" onClick={onConfirm}>
            Delete
          </FantasyButton>
        </div>
      </FantasyCard>
    </Modal>
  );
}
