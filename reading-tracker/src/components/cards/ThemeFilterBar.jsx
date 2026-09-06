import TagPill from '../common/TagPill';

export default function ThemeFilterBar({ themes, active, onToggle }) {
  if (themes.length === 0) return null;
  return (
    <div className="flex flex-wrap gap-1.5">
      {themes.map((t) => (
        <TagPill key={t} label={t} active={active === t} onClick={() => onToggle(t)} />
      ))}
    </div>
  );
}
