export interface ResumeItem {
  id: number;
  file_name: string;
  extracted_skills: string[];
  created_at: string;
}

export interface JobItem {
  id: number;
  title: string;
  company: string;
  extracted_skills: string[];
  created_at: string;
}

export interface AnalysisResult {
  id: number;
  overall_score: number;
  missing_skills: string[];
  matched_skills: string[];
  improvement_suggestions: string[];
  analysis_summary: string;
  score_breakdown: {
    technical_skills_score: number;
    experience_score: number;
    keyword_score: number;
    education_project_score: number;
    embedding_similarity_score: number;
  };
  resume_id: number;
  job_description_id: number;
  created_at: string;
  talent_pipeline?: {
    orchestration_mode: string;
    pipeline_version: string;
    parsed_resume_payload: {
      candidate_summary: string;
      skills: string[];
      keywords: string[];
      experience_years: number;
      education_summary: string;
      project_summary: string;
      consistency_score: number;
      parsing_strategy: string;
    };
    stage_timings: Record<string, number>;
    retrieval_sources: string[];
    observability_metrics: {
      token_usage: number;
      latency_ms: number;
      hallucination_rate: number;
      provider_mode: string;
      target_latency_ms: number;
      within_target_latency: boolean;
      redis_configured?: boolean;
      cache_mode?: string;
    };
    agent_outputs: Record<string, unknown>;
  } | null;
}

export interface HistoryItem {
  analysis_id: number;
  resume_name: string;
  job_title: string;
  company: string;
  overall_score: number;
  missing_skills: string[];
  created_at: string;
}

export interface DashboardSummary {
  total_scans: number;
  average_score: number;
  top_score: number;
  recent_resume_names: string[];
  top_missing_skills: string[];
}

export interface TalentIntelligenceSummary {
  project_name: string;
  langchain_pipeline_enabled: boolean;
  pinecone_enabled: boolean;
  cache_status: {
    redis_configured: boolean;
    cache_mode: string;
  };
  observability: {
    total_runs: number;
    average_latency_ms: number;
    average_token_usage: number;
    average_hallucination_rate: number;
    latest_modes: string[];
  };
  latest_pipeline_modes: string[];
  latest_evaluation_metric: {
    model_name: string;
    precision_score: number;
    recall_score: number;
    f1_score: number;
    improvement_pct: number;
  };
  benchmark_report: BenchmarkReport;
}

export interface EvaluationMetric {
  id: number;
  model_name: string;
  dataset_name: string;
  precision_score: number;
  recall_score: number;
  f1_score: number;
  improvement_pct: number;
  notes: string;
  created_at: string;
}

export interface CandidateRankingResponse {
  snapshot_id: number;
  job_description_id: number;
  ranking_summary: string;
  candidates: {
    resume_id: number;
    file_name: string;
    overall_score: number;
    matched_skills: string[];
    missing_skills: string[];
    summary: string;
  }[];
}

export interface BenchmarkReport {
  dataset_name: string;
  resume_count: number;
  average_latency_ms: number;
  p95_latency_ms: number;
  baseline_latency_ms: number;
  latency_improvement_pct: number;
  average_match_score: number;
  average_keyword_score: number;
  average_skill_match_score: number;
  benchmark_notes: string;
}
