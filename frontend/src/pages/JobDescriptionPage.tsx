import { FormEvent, useState } from "react";
import { api } from "../lib/api";

const starterDescription = `Senior AI Platform Engineer

We are looking for a Python and FastAPI engineer to build talent intelligence workflows with PostgreSQL, pgvector, Pinecone, Redis, LangChain, embeddings, RAG, Docker, React, and TypeScript experience.`;

export function JobDescriptionPage() {
  const [title, setTitle] = useState("Senior AI Platform Engineer");
  const [company, setCompany] = useState("SkillMatch Labs");
  const [content, setContent] = useState(starterDescription);
  const [status, setStatus] = useState("");

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    const response = await api.post("/api/job-description", { title, company, content });
    setStatus(`Saved job description #${response.data.id} with skills: ${response.data.extracted_skills.join(", ")}`);
  }

  return (
    <section className="card p-8">
      <p className="pill">Job Description Input</p>
      <h1 className="mt-4 font-display text-3xl font-extrabold">Paste Job Description</h1>
      <p className="mt-3 max-w-3xl text-ink/65">
        Create reusable job descriptions for repeated screening and candidate ranking. These entries feed the structured parsing, hybrid RAG retrieval, skill matching, agentic ranking, and observability pipeline.
      </p>

      <form onSubmit={handleSubmit} className="mt-8 space-y-5">
        <div className="grid gap-5 md:grid-cols-2">
          <label className="block">
            <span className="text-sm font-semibold text-ink">Job Title</span>
            <input
              value={title}
              onChange={(event) => setTitle(event.target.value)}
              className="mt-2 w-full rounded-2xl border border-ink/15 px-4 py-3"
            />
          </label>
          <label className="block">
            <span className="text-sm font-semibold text-ink">Company</span>
            <input
              value={company}
              onChange={(event) => setCompany(event.target.value)}
              className="mt-2 w-full rounded-2xl border border-ink/15 px-4 py-3"
            />
          </label>
        </div>

        <label className="block">
          <span className="text-sm font-semibold text-ink">Description</span>
          <textarea
            value={content}
            onChange={(event) => setContent(event.target.value)}
            rows={16}
            className="mt-2 w-full rounded-3xl border border-ink/15 px-4 py-4"
          />
        </label>

        <button type="submit" className="rounded-full bg-accent px-5 py-3 text-sm font-semibold text-white">
          Save Job Description
        </button>
      </form>

      <div className="mt-6 rounded-3xl bg-ink/5 p-5 text-sm text-ink/70">
        {status || "Saved job descriptions will appear in the upload flow."}
      </div>
    </section>
  );
}
