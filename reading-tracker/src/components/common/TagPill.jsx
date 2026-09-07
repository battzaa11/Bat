export default function TagPill({ label, active = false, onClick, removable = false, onRemove }) {
  const Tag = onClick ? 'button' : 'span';
  return (
    <Tag
      type={onClick ? 'button' : undefined}
      onClick={onClick}
      className={`inline-flex items-center gap-1.5 rounded-full border px-3 py-1.5 text-xs font-medium ${
        active ? 'border-rule bg-rule/10 text-rule-700' : 'border-sepia-700/30 text-sepia-700'
      }`}
    >
      {label}
      {removable && (
        <span
          onClick={(e) => {
            e.stopPropagation();
            onRemove?.();
          }}
          className="cursor-pointer text-sepia-500 hover:text-rule"
        >
          ×
        </span>
      )}
    </Tag>
  );
}
