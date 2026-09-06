import Modal from './Modal';
import Card from './Card';
import Button from './Button';

export default function ConfirmDialog({ open, title, message, onConfirm, onCancel }) {
  return (
    <Modal open={open} onClose={onCancel}>
      <Card className="p-6 text-center">
        <h3 className="font-display text-lg font-bold text-ink-900">{title}</h3>
        <p className="mt-2 text-sm text-ink-700">{message}</p>
        <div className="mt-5 flex justify-center gap-3">
          <Button variant="outline" onClick={onCancel}>
            Cancel
          </Button>
          <Button variant="danger" onClick={onConfirm}>
            Delete
          </Button>
        </div>
      </Card>
    </Modal>
  );
}
