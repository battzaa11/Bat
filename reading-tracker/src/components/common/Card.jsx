export default function Card({ children, className = '', as: Tag = 'div', ...rest }) {
  return (
    <Tag className={`card-surface rounded-sm border border-sepia-700/30 text-ink-900 ${className}`} {...rest}>
      {children}
    </Tag>
  );
}
