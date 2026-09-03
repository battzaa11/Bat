export default function FantasyCard({ children, className = '', glow = false, as: Tag = 'div', ...rest }) {
  return (
    <Tag
      className={`parchment-surface rounded-2xl border border-gold-700/40 shadow-parchment text-ink-900 ${
        glow ? 'shadow-glow' : ''
      } ${className}`}
      {...rest}
    >
      {children}
    </Tag>
  );
}
