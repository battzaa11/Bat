const VARIANTS = {
  primary: 'bg-ink-900 text-paper-100 border-ink-900 hover:bg-ink-700',
  outline: 'bg-transparent text-ink-900 border-sepia-700/50 hover:border-ink-900',
  danger: 'bg-transparent text-rule border-rule/50 hover:bg-rule/10',
};

export default function Button({
  children,
  variant = 'primary',
  className = '',
  as: Tag = 'button',
  disabled = false,
  ...rest
}) {
  return (
    <Tag
      disabled={disabled}
      className={`inline-flex items-center justify-center gap-2 rounded-sm border px-4 py-2 font-display text-sm font-semibold tracking-wide transition-colors active:scale-95 disabled:cursor-not-allowed disabled:opacity-50 ${VARIANTS[variant]} ${className}`}
      {...rest}
    >
      {children}
    </Tag>
  );
}
