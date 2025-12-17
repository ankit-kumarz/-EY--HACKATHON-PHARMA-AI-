export interface QueryRequest {
  query: string;
  country?: string;
  molecule?: string;
  indication?: string;
  chat_history?: Array<{ role: string; content: string }>;
}

export interface AgentOutput {
  agent_name: string;
  status: 'completed' | 'error' | 'pending';
  data: Record<string, any>;
  execution_time_ms?: number;
  error?: string;
}

export interface SynthesisResult {
  summary: string;
  key_points: string[];
  implications: string;
  next_steps?: string[];
}

export interface ReportData {
  title: string;
  executive_summary: string;
  sections: Record<string, any>;
  risk_assessment: Record<string, any>;
  strategic_recommendation: string;
  download_url?: string;
}

export interface QueryResponse {
  query_id: string;
  query: string;
  timestamp: string;
  status: 'completed' | 'processing' | 'error';
  synthesis: SynthesisResult;
  agent_outputs: Record<string, AgentOutput>;
  report_data: ReportData;
}
