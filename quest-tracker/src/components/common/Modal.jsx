export default function Modal({ open, onClose, children, maxWidth = 'max-w-md' }) {
  if (!open) return null;
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
      <div className="absolute inset-0 bg-ink-900/80 backdrop-blur-sm" onClick={onClose} />
      <div className={`relative w-full ${maxWidth} animate-popIn`}>{children}</div>
    </div>
  );
}
