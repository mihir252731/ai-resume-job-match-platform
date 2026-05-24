import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { api } from "../lib/api";
import type { AnalysisResult } from "../types";

function BreakdownBar({ label, value }: { label: string; value: number }) {
  return (
    <div>
      <div className="mb-2 flex items-center justify-between text-sm font-semibold text-ink">
        <span>{label}</span>
        <span>{value}%</span>
      </div>
      <div className="h-3 rounded-full bg-ink/10">
        <div className="h-3 rounded-full bg-accent" style={{ width: `${Math.max(4, value)}%` }} />
      </div>
    </div>
  );
}

export function ResultPage() {
  const { id } = useParams();
  const [result, setResult] = useState<AnalysisResult | null>(null);

  useEffect(() => {
    if (!id) return;
    void api.get<AnalysisResult>(`/api/results/${id}`).then((response) => setResult(response.data));
  }, [id]);

  if (!result) {
    return <div className="card p-8">Loading analysis result...</div>;
  }

  return (
    <div className="space-y-6">
      <section className="grid gap-6 lg:grid-cols-[1.2fr_0.8fr]">
        <div className="card p-8">
          <p className="pill">Analysis Result</p>
          <h1 className="mt-4 font-display text-4xl font-extrabold">Match Score: {result.overall_score}%</h1>
          <p className="mt-4 max-w-3xl text-base leading-7 text-ink/70">{result.analysis_summary}</p>
          <div className="mt-6 flex flex-wrap gap-3">
            {result.matched_skills.map((skill) => (
              <span key={skill} className="rounded-full bg-accent/10 px-4 py-2 text-sm font-semibold text-accent">
                {skill}
              </span>
            ))}
          </div>
        </div>
        <div className="card p-8">
          <h2 className="font-display text-2xl font-bold">Skill Gaps</h2>
          <div className="mt-5 flex flex-wrap gap-3">
            {result.missing_skills.length ? (
              result.missing_skills.map((skill) => (
                <span key={skill} className="rounded-full bg-coral/10 px-4 py-2 text-sm font-semibold text-coral">
                  {skill}
                </span>
              ))
            ) : (
              <p className="text-ink/60">No major missing skills detected.</p>
            )}
          </div>
        </div>
      </section>

      <section className="grid gap-6 lg:grid-cols-2">
        <div className="card p-8">
          <h2 className="font-display text-2xl font-bold">Score Breakdown</h2>
          <div className="mt-6 space-y-5">
            <BreakdownBar label="Technical Skills Match" value={result.score_breakdown.technical_skills_score} />
            <BreakdownBar label="Experience Match" value={result.score_breakdown.experience_score} />
            <BreakdownBar label="Keyword Match" value={result.score_breakdown.keyword_score} />
            <BreakdownBar label="Education / Project Match" value={result.score_breakdown.education_project_score} />
            <BreakdownBar label="Embedding Similarity" value={result.score_breakdown.embedding_similarity_score} />
          </div>
        </div>

        <div className="card p-8">
          <h2 className="font-display text-2xl font-bold">Improvement Suggestions</h2>
          <div className="mt-5 space-y-4">
            {result.improvement_suggestions.map((suggestion) => (
              <div key={suggestion} className="rounded-3xl bg-ink/5 px-5 py-4 text-sm leading-7 text-ink/75">
                {suggestion}
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}

