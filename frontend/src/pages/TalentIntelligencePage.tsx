import { useEffect, useState } from "react";
import { api } from "../lib/api";
import type { BenchmarkReport, CandidateRankingResponse, EvaluationMetric, JobItem, TalentIntelligenceSummary } from "../types";

export function TalentIntelligencePage() {
  const [summary, setSummary] = useState<TalentIntelligenceSummary | null>(null);
  const [metrics, setMetrics] = useState<EvaluationMetric[]>([]);
  const [jobs, setJobs] = useState<JobItem[]>([]);
  const [selectedJobId, setSelectedJobId] = useState<number | null>(null);
  const [ranking, setRanking] = useState<CandidateRankingResponse | null>(null);
  const [benchmark, setBenchmark] = useState<BenchmarkReport | null>(null);

  useEffect(() => {
    void Promise.all([
      api.get<TalentIntelligenceSummary>("/api/talent-intelligence/summary"),
      api.get<EvaluationMetric[]>("/api/talent-intelligence/evaluation"),
      api.get<BenchmarkReport>("/api/talent-intelligence/benchmarks"),
      api.get<JobItem[]>("/api/job-descriptions"),
    ]).then(([summaryResponse, metricsResponse, benchmarkResponse, jobsResponse]) => {
      setSummary(summaryResponse.data);
      setMetrics(metricsResponse.data);
      setBenchmark(benchmarkResponse.data);
      setJobs(jobsResponse.data);
      if (jobsResponse.data.length) {
        setSelectedJobId(jobsResponse.data[0].id);
      }
    });
  }, []);

  async function runRanking() {
    if (!selectedJobId) return;
    const response = await api.post<CandidateRankingResponse>("/api/talent-intelligence/rank-candidates", {
      job_description_id: selectedJobId,
      top_k: 5,
    });
    setRanking(response.data);
  }

  return (
    <div className="space-y-6">
      <section className="card p-8">
        <p className="pill">Talent Intelligence Layer</p>
        <h1 className="mt-4 font-display text-4xl font-extrabold">AI-Powered Talent Intelligence & Resume Screening Platform</h1>
        <p className="mt-3 max-w-3xl text-ink/65">
          This upgraded experience adds LangChain-style orchestration, Pinecone-ready hybrid RAG retrieval, Redis-aware caching,
          reproducible synthetic benchmark reporting, skill evaluation metrics, agentic ranking, and AI observability on top of the original screening workflow.
        </p>
      </section>

      <section className="grid gap-6 lg:grid-cols-3">
        <div className="card p-6">
          <h2 className="font-display text-2xl font-bold">Pipeline Status</h2>
          <p className="mt-3 text-sm text-ink/65">
            LangChain orchestration: <span className="font-semibold text-ink">{summary?.langchain_pipeline_enabled ? "Enabled" : "Fallback Mode"}</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Pinecone: <span className="font-semibold text-ink">{summary?.pinecone_enabled ? "Configured" : "Ready for configuration"}</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Cache mode: <span className="font-semibold text-ink">{summary?.cache_status.cache_mode ?? "in-memory"}</span>
          </p>
        </div>
        <div className="card p-6">
          <h2 className="font-display text-2xl font-bold">AI Observability</h2>
          <p className="mt-3 text-sm text-ink/65">
            Total runs: <span className="font-semibold text-ink">{summary?.observability.total_runs ?? 0}</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Avg latency: <span className="font-semibold text-ink">{summary?.observability.average_latency_ms ?? 0} ms</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Avg hallucination rate:{" "}
            <span className="font-semibold text-ink">{((summary?.observability.average_hallucination_rate ?? 0) * 100).toFixed(1)}%</span>
          </p>
        </div>
        <div className="card p-6">
          <h2 className="font-display text-2xl font-bold">Recruitment Model Metrics</h2>
          <p className="mt-3 text-sm text-ink/65">
            Precision: <span className="font-semibold text-ink">{summary?.latest_evaluation_metric.precision_score ?? 0}</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Recall: <span className="font-semibold text-ink">{summary?.latest_evaluation_metric.recall_score ?? 0}</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            F1: <span className="font-semibold text-ink">{summary?.latest_evaluation_metric.f1_score ?? 0}</span>
          </p>
        </div>
      </section>

      <section className="grid gap-6 lg:grid-cols-2">
        <div className="card p-6">
          <h2 className="font-display text-2xl font-bold">Local Benchmark Report</h2>
          <p className="mt-3 text-sm text-ink/65">
            Dataset: <span className="font-semibold text-ink">{benchmark?.dataset_name ?? "Not generated yet"}</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Synthetic resumes: <span className="font-semibold text-ink">{benchmark?.resume_count ?? 0}</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Avg latency / P95:{" "}
            <span className="font-semibold text-ink">
              {benchmark ? `${benchmark.average_latency_ms} ms / ${benchmark.p95_latency_ms} ms` : "0 ms / 0 ms"}
            </span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Improvement vs baseline: <span className="font-semibold text-ink">{benchmark?.latency_improvement_pct ?? 0}%</span>
          </p>
          <p className="mt-4 text-sm leading-7 text-ink/60">{benchmark?.benchmark_notes}</p>
        </div>

        <div className="card p-6">
          <h2 className="font-display text-2xl font-bold">Scoring Quality Snapshot</h2>
          <p className="mt-3 text-sm text-ink/65">
            Avg match score: <span className="font-semibold text-ink">{benchmark?.average_match_score ?? 0}</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Avg keyword score: <span className="font-semibold text-ink">{benchmark?.average_keyword_score ?? 0}</span>
          </p>
          <p className="mt-2 text-sm text-ink/65">
            Avg skill match score: <span className="font-semibold text-ink">{benchmark?.average_skill_match_score ?? 0}</span>
          </p>
          <p className="mt-4 text-sm leading-7 text-ink/60">
            These metrics come from a deterministic local benchmark harness, which keeps the project fully verifiable even without external model credentials.
          </p>
        </div>
      </section>

      <section className="grid gap-6 lg:grid-cols-[0.95fr_1.05fr]">
        <div className="card p-6">
          <h2 className="font-display text-2xl font-bold">Agentic Candidate Ranking</h2>
          <p className="mt-3 text-sm leading-7 text-ink/65">
            Run the ranking agent across stored resumes for a selected job description. This preserves the existing scoring logic while adding richer ranking intelligence.
          </p>
          <label className="mt-6 block text-sm font-semibold text-ink">Job Description</label>
          <select
            value={selectedJobId ?? ""}
            onChange={(event) => setSelectedJobId(Number(event.target.value))}
            className="mt-2 w-full rounded-2xl border border-ink/15 bg-white px-4 py-3"
          >
            {jobs.map((job) => (
              <option key={job.id} value={job.id}>
                {job.title} - {job.company}
              </option>
            ))}
          </select>
          <button onClick={() => void runRanking()} className="mt-5 rounded-full bg-accent px-5 py-3 text-sm font-semibold text-white">
            Run Candidate Ranking
          </button>
        </div>

        <div className="card p-6">
          <h2 className="font-display text-2xl font-bold">Evaluation Tracking</h2>
          <div className="mt-5 space-y-4">
            {metrics.map((metric) => (
              <div key={metric.id} className="rounded-3xl border border-ink/10 px-5 py-4">
                <p className="font-semibold text-ink">{metric.model_name}</p>
                <p className="mt-1 text-sm text-ink/60">{metric.dataset_name}</p>
                <p className="mt-3 text-sm text-ink/65">
                  Precision / Recall / F1:{" "}
                  <span className="font-semibold text-ink">
                    {metric.precision_score} / {metric.recall_score} / {metric.f1_score}
                  </span>
                </p>
                <p className="mt-1 text-sm text-ink/65">
                  Improvement: <span className="font-semibold text-ink">{metric.improvement_pct}%</span>
                </p>
                <p className="mt-2 text-sm leading-7 text-ink/60">{metric.notes}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="card p-6">
        <h2 className="font-display text-2xl font-bold">Ranking Results</h2>
        <p className="mt-2 text-sm leading-7 text-ink/65">
          {ranking?.ranking_summary ?? "Run the ranking workflow to view ranked candidates and agentic rationale."}
        </p>
        <div className="mt-6 grid gap-4">
          {ranking?.candidates.map((candidate) => (
            <div key={candidate.resume_id} className="rounded-3xl border border-ink/10 px-5 py-4">
              <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
                <div>
                  <p className="font-semibold text-ink">{candidate.file_name}</p>
                  <p className="mt-2 text-sm text-ink/60">{candidate.summary}</p>
                  <div className="mt-3 flex flex-wrap gap-2">
                    {candidate.matched_skills.map((skill) => (
                      <span key={skill} className="rounded-full bg-accent/10 px-3 py-1 text-xs font-semibold text-accent">
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>
                <span className="rounded-full bg-ink px-4 py-2 text-sm font-bold text-white">
                  {candidate.overall_score}%
                </span>
              </div>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
