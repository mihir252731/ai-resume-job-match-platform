import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../lib/api";
import type { HistoryItem } from "../types";

export function HistoryPage() {
  const [history, setHistory] = useState<HistoryItem[]>([]);

  useEffect(() => {
    void api.get<HistoryItem[]>("/api/history").then((response) => setHistory(response.data));
  }, []);

  return (
    <section className="card p-8">
      <p className="pill">History of Previous Scans</p>
      <h1 className="mt-4 font-display text-3xl font-extrabold">Previous Scans</h1>
      <p className="mt-3 text-ink/65">
        Every analysis is stored with score breakdowns, missing skills, timestamps, and the new talent-intelligence pipeline metadata for repeated benchmarking.
      </p>

      <div className="mt-8 space-y-4">
        {history.map((item) => (
          <div key={item.analysis_id} className="rounded-3xl border border-ink/10 px-5 py-4">
            <div className="flex flex-col gap-4 md:flex-row md:items-center md:justify-between">
              <div>
                <p className="font-semibold text-ink">{item.resume_name}</p>
                <p className="text-sm text-ink/60">
                  {item.job_title} at {item.company}
                </p>
                <p className="mt-2 text-sm text-ink/50">{new Date(item.created_at).toLocaleString()}</p>
              </div>
              <div className="flex items-center gap-3">
                <span className="rounded-full bg-accent/10 px-4 py-2 text-sm font-bold text-accent">
                  {item.overall_score}%
                </span>
                <Link to={`/results/${item.analysis_id}`} className="rounded-full bg-ink px-4 py-2 text-sm font-semibold text-white">
                  View Result
                </Link>
              </div>
            </div>
          </div>
        ))}
        {!history.length && <p className="text-ink/60">No analyses saved yet.</p>}
      </div>
    </section>
  );
}
