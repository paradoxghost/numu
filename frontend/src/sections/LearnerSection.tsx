import { LearnerCard, LearnerDetail } from '../types';

export const LearnerSection = ({
  learners,
  total,
  selected,
  setSelected,
}: {
  learners: LearnerCard[];
  total: number;
  selected: LearnerDetail | null;
  setSelected: (id: string) => void;
}) => (
  <section className="card">
    <h2>4) Unified Learner Profile</h2>
    <div className="split">
      <div>
        <h4>Learner List ({total})</h4>
        {!learners.length ? <p>No learners match current filters.</p> : (
          <table>
            <thead><tr><th>Name</th><th>Channel</th><th>Region</th><th>Track</th></tr></thead>
            <tbody>
              {learners.map((x) => (
                <tr key={x.learner_id} onClick={() => setSelected(x.learner_id)}>
                  <td>{x.name}</td><td>{x.channel}</td><td>{x.region}</td><td>{x.track}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
      <div>
        <h4>Profile Detail</h4>
        {!selected ? <p>Select a learner.</p> : (
          <div className="profile-card">
            <p><strong>Admin view:</strong> {selected.name} | {selected.email || '-'} | {selected.phone || '-'}</p>
            <p><strong>Demographics:</strong> {selected.age_range}, {selected.employment_status}, {selected.job_level}, {selected.industry}</p>
            <p><strong>Program:</strong> {selected.selected_training_track} via {selected.channel} / {selected.entity_name}</p>
            <p><strong>Skill Level:</strong> {selected.self_assessed_skill_level}</p>
            <div>
              {selected.provider_progress.map((p) => (
                <span className="badge" key={p.provider_name}>{p.provider_name}: {p.completion_status} ({p.progress_percent}%)</span>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  </section>
);
