export default function Card({ children, className = '', as: Tag = 'div', ...rest }) {
  return (
    <Tag className={`bg-paper-50 rounded-2xl border border-paper-500 shadow-sm text-ink-900 ${className}`} {...rest}>
      {children}
    </Tag>
  );
}
