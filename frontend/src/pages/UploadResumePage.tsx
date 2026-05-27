import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../lib/api";
import type { JobItem, ResumeItem } from "../types";

export function UploadResumePage() {
  const [file, setFile] = useState<File | null>(null);
  const [resumeId, setResumeId] = useState<number | null>(null);
  const [jobs, setJobs] = useState<JobItem[]>([]);
  const [jobId, setJobId] = useState<number | null>(null);
  const [status, setStatus] = useState<string>("");
  const navigate = useNavigate();

  useEffect(() => {
    void api.get<JobItem[]>("/api/job-descriptions").then((response) => {
      setJobs(response.data);
      if (response.data.length) {
        setJobId(response.data[0].id);
      }
    });
  }, []);

  async function handleUpload() {
    if (!file) {
      setStatus("Choose a resume file first.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    setStatus("Uploading and parsing resume...");
    const uploadResponse = await api.post<ResumeItem>("/api/resume/upload", formData, {
      headers: { "Content-Type": "multipart/form-data" },
    });
    setResumeId(uploadResponse.data.id);
    setStatus(`Resume uploaded. Extracted skills: ${uploadResponse.data.extracted_skills.join(", ") || "none detected yet"}.`);
  }

  async function handleAnalyze() {
    if (!resumeId || !jobId) {
      setStatus("Upload a resume and select a job description first.");
      return;
    }

    setStatus("Running hybrid analysis...");
    const response = await api.post("/api/analyze", {
      resume_id: resumeId,
      job_description_id: jobId,
    });
    navigate(`/results/${response.data.id}`);
  }

  return (
    <div className="grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
      <section className="card p-8">
        <p className="pill">Step 1</p>
        <h1 className="mt-4 font-display text-3xl font-extrabold">Upload Resume</h1>
        <p className="mt-3 max-w-2xl text-ink/65">
          Upload a PDF or text resume. The backend now runs structured parsing, agentic reasoning hooks, skill extraction, experience estimation, and talent-intelligence observability tracking while preserving the original flow.
        </p>

        <div className="mt-8 rounded-3xl border border-dashed border-ink/20 bg-ink/5 p-8">
          <input
            type="file"
            accept=".pdf,.txt,.md"
            onChange={(event) => setFile(event.target.files?.[0] ?? null)}
            className="block w-full text-sm"
          />
          <button
            onClick={() => void handleUpload()}
            className="mt-5 rounded-full bg-accent px-5 py-3 text-sm font-semibold text-white"
          >
            Upload & Parse Resume
          </button>
        </div>

        <div className="mt-8">
          <p className="text-sm font-semibold uppercase tracking-[0.2em] text-ink/40">Status</p>
          <p className="mt-2 text-sm leading-7 text-ink/70">{status || "Waiting for upload."}</p>
        </div>
      </section>

      <section className="card p-8">
        <p className="pill">Step 2</p>
        <h2 className="mt-4 font-display text-3xl font-extrabold">Run Analysis</h2>
        <p className="mt-3 text-ink/65">
          Choose a job description, then run the hybrid scoring pipeline with keyword overlap, experience, education/project relevance, embedding similarity, and LangChain-style orchestration metadata.
        </p>

        <label className="mt-8 block text-sm font-semibold text-ink">Job Description</label>
        <select
          value={jobId ?? ""}
          onChange={(event) => setJobId(Number(event.target.value))}
          className="mt-2 w-full rounded-2xl border border-ink/15 bg-white px-4 py-3"
        >
          {jobs.map((job) => (
            <option key={job.id} value={job.id}>
              {job.title} - {job.company}
            </option>
          ))}
        </select>

        <button
          onClick={() => void handleAnalyze()}
          className="mt-8 rounded-full bg-ink px-5 py-3 text-sm font-semibold text-white"
        >
          Analyze Resume Match
        </button>

        <div className="mt-8 rounded-3xl bg-amber/10 p-5">
          <p className="font-semibold text-amber">Demo-friendly flow</p>
          <p className="mt-2 text-sm leading-7 text-ink/70">
            The app still works without hosted keys by using local deterministic embeddings and rule-based intelligence, while optionally supporting OpenAI, Hugging Face, LangChain, Pinecone, and Redis in production.
          </p>
        </div>
      </section>
    </div>
  );
}
