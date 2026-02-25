import { DataTable } from '../components/DataTable';
import { EmptyState } from '../components/EmptyState';
import { LearnerProfileDrawer } from '../components/LearnerProfileDrawer';
import { LearnerDetailData, LearnerListData } from '../types';

export const LearnerProfileSection = ({
  data,
  selected,
  onSelect,
  search,
  setSearch,
}: {
  data: LearnerListData;
  selected: LearnerDetailData | null;
  onSelect: (id: string) => void;
  search: string;
  setSearch: (v: string) => void;
}) => (
  <section className="card">
    <h2>4) Unified Learner Profile</h2>
    <input placeholder="Search name or email" value={search} onChange={(e) => setSearch(e.target.value)} />
    <div className="split" style={{ marginTop: 8 }}>
      <div>
        <h4>Learners ({data.pagination.total})</h4>
        {!data.items.length ? <EmptyState message="No learners match the selected filters/search." /> : (
          <DataTable headers={["Name", "Email", "Channel", "Region", "Track"]}>
            {data.items.map((x) => (
              <tr key={x.learner_id} onClick={() => onSelect(x.learner_id)}>
                <td>{x.name}</td><td>{x.email || '-'}</td><td>{x.channel}</td><td>{x.region}</td><td>{x.track}</td>
              </tr>
            ))}
          </DataTable>
        )}
      </div>
      <div>
        <h4>Learner detail</h4>
        <LearnerProfileDrawer learner={selected} />
      </div>
    </div>
  </section>
);
