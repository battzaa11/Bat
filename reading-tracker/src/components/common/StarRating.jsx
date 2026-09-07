export default function StarRating({ value = 0, onChange, readOnly = false }) {
  const stars = [1, 2, 3, 4, 5];
  // readOnly renders plain spans (not buttons) so this can be nested inside
  // an already-clickable row (e.g. a book card) without invalid nested
  // interactive elements.
  const Tag = readOnly ? 'span' : 'button';
  return (
    <div className="flex gap-1">
      {stars.map((n) => (
        <Tag
          key={n}
          type={readOnly ? undefined : 'button'}
          onClick={readOnly ? undefined : () => onChange?.(n)}
          className={`text-lg leading-none ${n <= (value || 0) ? 'text-amber-500' : 'text-paper-700'}`}
          aria-label={`${n} star${n > 1 ? 's' : ''}`}
        >
          ★
        </Tag>
      ))}
    </div>
  );
}
