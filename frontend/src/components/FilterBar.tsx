import { Filters } from '../types';

export const FilterBar = ({ filters, setFilters }: { filters: Filters; setFilters: (f: Filters) => void }) => {
  const update = (k: keyof Filters, v: string) => setFilters({ ...filters, [k]: v || undefined });

  return (
    <div className="card">
      <h3>Global Filters</h3>
      <div className="grid">
        <select value={filters.channel || ''} onChange={(e) => update('channel', e.target.value)}>
          <option value="">All Channels</option>
          <option>Universities</option><option>Syndicates</option><option>Public Sector</option><option>NGOs</option><option>Employers</option>
        </select>
        <input placeholder="Region" value={filters.region || ''} onChange={(e) => update('region', e.target.value)} />
        <input placeholder="Track" value={filters.track || ''} onChange={(e) => update('track', e.target.value)} />
        <select value={filters.provider || ''} onChange={(e) => update('provider', e.target.value)}>
          <option value="">All Providers</option><option>Microsoft</option><option>Oracle</option>
        </select>
        <input type="date" value={filters.date_from || ''} onChange={(e) => update('date_from', e.target.value)} />
        <input type="date" value={filters.date_to || ''} onChange={(e) => update('date_to', e.target.value)} />
      </div>
      <div style={{ marginTop: 8 }}><button onClick={() => setFilters({})}>Clear all</button></div>
    </div>
  );
};
