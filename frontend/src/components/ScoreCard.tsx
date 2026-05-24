interface ScoreCardProps {
  title: string;
  value: number | string;
  subtitle: string;
}

export function ScoreCard({ title, value, subtitle }: ScoreCardProps) {
  return (
    <div className="card p-6">
      <p className="text-sm font-semibold uppercase tracking-[0.2em] text-ink/45">{title}</p>
      <p className="mt-3 font-display text-4xl font-extrabold text-ink">{value}</p>
      <p className="mt-2 text-sm text-ink/60">{subtitle}</p>
    </div>
  );
}

