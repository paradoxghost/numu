export type Filters = {
  channel?: string;
  entity_name?: string;
  region?: string;
  city?: string;
  track?: string;
  provider?: string;
  date_from?: string;
  date_to?: string;
};

export type ApiWrapper<T> = {
  success: boolean;
  data: T;
  filters_applied?: Record<string, string | null | number>;
  meta?: { total_records?: number; last_updated?: string; cache_loaded_at?: string };
};

export type SummaryData = {
  total_learners: number;
  total_completed_submissions: number;
  active_regions_count: number;
  active_entities_count: number;
  top_channel: string | null;
  top_track: string | null;
  last_response_date: string | null;
  provider_completion_summary: Array<{ provider_name: string; completed: number }>;
};

export type DisseminationData = {
  registrations_by_channel: Array<{ channel: string; count: number }>;
  subentity_breakdown: Array<{ channel: string; entity_name: string; count: number }>;
  registrations_over_time: Array<{ date: string; count: number }>;
  track_uptake_by_channel: Array<{ channel: string; track: string; count: number }>;
  top_entities: Array<{ entity_name: string; channel: string; count: number }>;
  conversion_proxy: Array<{ channel: string; learners: number; completed_any_provider: number; completion_rate: number }>;
};

export type InterestsData = {
  track_demand: Array<{ track: string; count: number }>;
  motivations_distribution: Array<{ motivation: string; count: number }>;
  challenges_distribution: Array<{ challenge: string; count: number }>;
  preferred_learning_format_distribution: Array<{ format: string; count: number }>;
  skill_level_distribution: Array<{ skill_level: string; count: number }>;
};

export type GeographyData = {
  regional_distribution: Array<{ region: string; count: number }>;
  city_distribution: Array<{ city: string; region: string; count: number }>;
  underrepresented_regions: Array<{ region: string; count: number; gap_score: number }>;
  channel_effectiveness_by_region: Array<{ region: string; channel: string; count: number }>;
};

export type ProviderStatus = {
  provider_name: string;
  progress_percent: number;
  completion_status: string;
  certificate_status?: string;
};

export type LearnerListData = {
  items: Array<{
    learner_id: string;
    name: string;
    email?: string;
    region: string;
    channel: string;
    entity_name: string;
    track: string;
    provider_status: ProviderStatus[];
  }>;
  pagination: { page: number; limit: number; total: number; total_pages: number };
};

export type LearnerDetailData = {
  learner_id: string;
  admin: { name: string; email?: string; phone?: string };
  demographics: { age_range: string; employment_status: string; job_level: string; industry: string; years_of_experience: string };
  program: {
    selected_training_track: string;
    channel: string;
    entity_name: string;
    preferred_learning_format: string;
    self_assessed_skill_level: string;
    motivations: string[];
    reported_challenges: string[];
  };
  location: { country: string; region: string; city: string };
  provider_status: ProviderStatus[];
  meta: { created_at: string; updated_at: string; source_response_id: string };
};
