export interface Candidate {
  id: string;
  name?: string;
  githubUrl?: string;
  usernames?: string[];
  emails?: string[];
  domains?: string[];
  locationHint?: string;
  companyHint?: string;
}

export interface EvidenceItem {
  source: string;
  url: string;
  date: string;
  type: string;
  snippet?: string;
  metrics: Record<string, unknown>;
}

export interface Score {
  score: number;
  evidence: EvidenceItem[];
}

export interface ScoreCard {
  delivery: Score;
  quality: Score;
  learning: Score;
  teamwork: Score;
  product: Score;
  innovation: Score;
}

export interface Report {
  candidate: Candidate;
  scores: ScoreCard;
}
