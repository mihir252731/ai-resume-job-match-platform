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

