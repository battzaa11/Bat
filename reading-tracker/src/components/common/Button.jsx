const VARIANTS = {
  primary: 'bg-rule-500 text-white border-rule-500 hover:bg-rule-700 hover:border-rule-700',
  outline: 'bg-white text-ink-900 border-sepia-700/30 hover:border-ink-900',
  danger: 'bg-transparent text-red-600 border-red-600/40 hover:bg-red-600/10',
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
      className={`inline-flex items-center justify-center gap-2 rounded-full border px-5 py-2.5 font-display text-sm font-semibold tracking-wide transition-colors active:scale-95 disabled:cursor-not-allowed disabled:opacity-50 ${VARIANTS[variant]} ${className}`}
      {...rest}
    >
      {children}
    </Tag>
  );
}
