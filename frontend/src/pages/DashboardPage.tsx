import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { ScoreCard } from "../components/ScoreCard";
import { api } from "../lib/api";
import type { DashboardSummary, HistoryItem } from "../types";

const initialSummary: DashboardSummary = {
  total_scans: 0,
  average_score: 0,
  top_score: 0,
  recent_resume_names: [],
  top_missing_skills: [],
};

export function DashboardPage() {
  const [summary, setSummary] = useState(initialSummary);
  const [history, setHistory] = useState<HistoryItem[]>([]);
  const [searchQuery, setSearchQuery] = useState("Python FastAPI React PostgreSQL pgvector RAG Docker");
  const [searchResults, setSearchResults] = useState<
    { resume_id: number; file_name: string; skills: string[]; similarity_score: number }[]
  >([]);

  useEffect(() => {
    void Promise.all([
      api.get<DashboardSummary>("/api/dashboard/summary"),
      api.get<HistoryItem[]>("/api/history"),
    ]).then(([summaryResponse, historyResponse]) => {
      setSummary(summaryResponse.data);
      setHistory(historyResponse.data);
    });
  }, []);

  async function runSearch() {
    const response = await api.post("/api/search/resumes", {
      query: searchQuery,
      limit: 5,
    });
    setSearchResults(response.data);
  }

  return (
    <div className="space-y-8">
      <section className="grid gap-6 lg:grid-cols-[1.4fr_1fr]">
        <div className="card overflow-hidden">
          <div className="bg-hero px-8 py-10">
            <span className="pill">Hybrid Scoring + Embedding Similarity</span>
            <h1 className="mt-5 max-w-3xl font-display text-4xl font-extrabold tracking-tight text-ink md:text-5xl">
              Compare resumes to real job descriptions and surface the exact gaps worth fixing.
            </h1>
            <p className="mt-4 max-w-2xl text-base leading-7 text-ink/70">
              Upload a resume, paste a job description, and get technical skill overlap, experience alignment,
              missing keywords, semantic similarity, and concrete improvement suggestions.
            </p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link to="/upload" className="rounded-full bg-accent px-5 py-3 text-sm font-semibold text-white">
                Start New Analysis
              </Link>
              <Link to="/history" className="rounded-full bg-white px-5 py-3 text-sm font-semibold text-ink">
                View Previous Scans
              </Link>
            </div>
          </div>
        </div>
        <div className="grid gap-6">
          <ScoreCard title="Total Scans" value={summary.total_scans} subtitle="Completed resume-job comparisons" />
          <ScoreCard title="Average Score" value={`${summary.average_score}%`} subtitle="Average match across saved analyses" />
          <ScoreCard title="Best Score" value={`${summary.top_score}%`} subtitle="Top resume-job alignment score" />
        </div>
      </section>

      <section className="grid gap-6 lg:grid-cols-2">
        <div className="card p-6">
          <h2 className="font-display text-2xl font-bold">Top Missing Skills</h2>
          <div className="mt-5 flex flex-wrap gap-3">
            {summary.top_missing_skills.length ? (
              summary.top_missing_skills.map((skill) => (
                <span key={skill} className="rounded-full bg-coral/10 px-4 py-2 text-sm font-semibold text-coral">
                  {skill}
                </span>
              ))
            ) : (
              <p className="text-ink/60">No gaps recorded yet.</p>
            )}
          </div>
        </div>
        <div className="card p-6">
          <h2 className="font-display text-2xl font-bold">Recent Resume Uploads</h2>
          <div className="mt-5 space-y-3">
            {summary.recent_resume_names.length ? (
              summary.recent_resume_names.map((name) => (
                <div key={name} className="rounded-2xl bg-ink/5 px-4 py-3 text-sm font-medium text-ink">
                  {name}
                </div>
              ))
            ) : (
              <p className="text-ink/60">No resumes uploaded yet.</p>
            )}
          </div>
        </div>
      </section>

      <section className="card p-6">
        <div className="flex items-center justify-between">
          <h2 className="font-display text-2xl font-bold">Recent Analyses</h2>
          <Link to="/history" className="text-sm font-semibold text-accent">
            See all
          </Link>
        </div>
        <div className="mt-6 grid gap-4">
          {history.slice(0, 5).map((item) => (
            <div key={item.analysis_id} className="rounded-3xl border border-ink/10 px-5 py-4">
              <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
                <div>
                  <p className="font-semibold text-ink">{item.resume_name}</p>
                  <p className="text-sm text-ink/60">
                    {item.job_title} at {item.company}
                  </p>
                </div>
                <div className="flex items-center gap-3">
                  <span className="rounded-full bg-accent/10 px-4 py-2 text-sm font-bold text-accent">
                    {item.overall_score}%
                  </span>
                  <Link to={`/results/${item.analysis_id}`} className="text-sm font-semibold text-ink">
                    Open result
                  </Link>
                </div>
              </div>
            </div>
          ))}
          {!history.length && <p className="text-ink/60">Run an analysis to populate the dashboard.</p>}
        </div>
      </section>

      <section className="card p-6">
        <h2 className="font-display text-2xl font-bold">Embedding-Based Search</h2>
        <p className="mt-2 max-w-3xl text-sm leading-7 text-ink/65">
          Search uploaded resumes by semantic fit, not just exact keyword matches. This uses the cached embedding pipeline backed by PostgreSQL + pgvector.
        </p>
        <div className="mt-5 flex flex-col gap-3 md:flex-row">
          <input
            value={searchQuery}
            onChange={(event) => setSearchQuery(event.target.value)}
            className="w-full rounded-2xl border border-ink/15 px-4 py-3"
          />
          <button onClick={() => void runSearch()} className="rounded-full bg-ink px-5 py-3 text-sm font-semibold text-white">
            Search
          </button>
        </div>

        <div className="mt-6 grid gap-4">
          {searchResults.map((item) => (
            <div key={item.resume_id} className="rounded-3xl border border-ink/10 px-5 py-4">
              <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
                <div>
                  <p className="font-semibold text-ink">{item.file_name}</p>
                  <p className="mt-2 text-sm text-ink/60">{item.skills.join(", ") || "No extracted skills yet"}</p>
                </div>
                <span className="rounded-full bg-accent/10 px-4 py-2 text-sm font-bold text-accent">
                  {item.similarity_score}%
                </span>
              </div>
            </div>
          ))}
          {!searchResults.length && <p className="text-ink/60">Run a semantic search after uploading resumes.</p>}
        </div>
      </section>
    </div>
  );
}
