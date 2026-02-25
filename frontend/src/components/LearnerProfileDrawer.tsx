import { LearnerDetailData } from '../types';

export const LearnerProfileDrawer = ({ learner }: { learner: LearnerDetailData | null }) => {
  if (!learner) return <p>Select a learner.</p>;
  return (
    <div className="profile-card">
      <p><strong>Admin:</strong> {learner.admin.name} | {learner.admin.email || '-'} | {learner.admin.phone || '-'}</p>
      <p><strong>Demographics:</strong> {learner.demographics.age_range}, {learner.demographics.employment_status}, {learner.demographics.job_level}, {learner.demographics.industry}</p>
      <p><strong>Program:</strong> {learner.program.selected_training_track} via {learner.program.channel} / {learner.program.entity_name}</p>
      <p><strong>Location:</strong> {learner.location.region}, {learner.location.city}</p>
      <div>
        {learner.provider_status.map((p) => (
          <span key={p.provider_name} className="badge">{p.provider_name}: {p.completion_status} ({p.progress_percent}%)</span>
        ))}
      </div>
    </div>
  );
};
