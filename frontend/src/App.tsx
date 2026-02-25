import { useEffect, useState } from 'react';

import { ErrorState } from './components/ErrorState';
import { FilterBar } from './components/FilterBar';
import { LoadingState } from './components/LoadingState';
import { StatCard } from './components/StatCard';
import { DisseminationSection } from './sections/DisseminationSection';
import { GeographySection } from './sections/GeographySection';
import { InterestsSection } from './sections/InterestsSection';
import { LearnerProfileSection } from './sections/LearnerProfileSection';
import { getDissemination, getGeography, getInterests, getLearner, getLearners, getSummary } from './services/api';
import { DisseminationData, Filters, GeographyData, InterestsData, LearnerDetailData, LearnerListData, SummaryData } from './types';

const emptySummary: SummaryData = {
  total_learners: 0,
  total_completed_submissions: 0,
  active_regions_count: 0,
  active_entities_count: 0,
  top_channel: null,
  top_track: null,
  last_response_date: null,
  provider_completion_summary: [],
};

const emptyDissemination: DisseminationData = {
  registrations_by_channel: [],
  subentity_breakdown: [],
  registrations_over_time: [],
  track_uptake_by_channel: [],
  top_entities: [],
  conversion_proxy: [],
};

const emptyInterests: InterestsData = {
  track_demand: [],
  motivations_distribution: [],
  challenges_distribution: [],
  preferred_learning_format_distribution: [],
  skill_level_distribution: [],
};

const emptyGeography: GeographyData = {
  regional_distribution: [],
  city_distribution: [],
  underrepresented_regions: [],
  channel_effectiveness_by_region: [],
};

const emptyLearners: LearnerListData = { items: [], pagination: { page: 1, limit: 20, total: 0, total_pages: 1 } };

function App() {
  const [filters, setFilters] = useState<Filters>({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [summary, setSummary] = useState<SummaryData>(emptySummary);
  const [lastUpdated, setLastUpdated] = useState<string | null>(null);
  const [dissemination, setDissemination] = useState<DisseminationData>(emptyDissemination);
  const [interests, setInterests] = useState<InterestsData>(emptyInterests);
  const [geography, setGeography] = useState<GeographyData>(emptyGeography);
  const [learners, setLearners] = useState<LearnerListData>(emptyLearners);
  const [selectedLearner, setSelectedLearner] = useState<LearnerDetailData | null>(null);
  const [search, setSearch] = useState('');

  const loadData = async () => {
    setLoading(true);
    setError('');
    try {
      const [s, d, i, g, l] = await Promise.all([
        getSummary(filters),
        getDissemination(filters),
        getInterests(filters),
        getGeography(filters),
        getLearners(filters, 1, 20, search || undefined),
      ]);
      setSummary(s.data);
      setDissemination(d.data);
      setInterests(i.data);
      setGeography(g.data);
      setLearners(l.data);
      setLastUpdated(s.meta?.last_updated || null);
      setSelectedLearner(null);
    } catch {
      setError('Unable to load dashboard. Ensure backend is running and API key/mock mode is configured.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [JSON.stringify(filters), search]);

  const selectLearner = async (id: string) => {
    const detail = await getLearner(id);
    setSelectedLearner(detail.data);
  };

  return (
    <div className="app">
      <header className="card">
        <h1>NUMŪ National Program Monitoring & Analytics Dashboard</h1>
        <p>Survey-first, public-sector decision dashboard for MITAI admins.</p>
        <p><strong>Last updated:</strong> {lastUpdated || 'N/A'}</p>
        <div className="kpis">
          <StatCard label="Total learners" value={summary.total_learners} />
          <StatCard label="Active regions" value={summary.active_regions_count} />
          <StatCard label="Top channel" value={summary.top_channel || 'N/A'} />
          <StatCard label="Top track" value={summary.top_track || 'N/A'} />
        </div>
      </header>

      <FilterBar filters={filters} setFilters={setFilters} />
      {filters.entity_name && <div className="card"><strong>Drilldown:</strong> {filters.entity_name} <button onClick={() => setFilters({ ...filters, entity_name: undefined })}>Clear</button></div>}

      {loading && <LoadingState />}
      {error && <ErrorState message={error} />}
      {!loading && !error && (
        <>
          <DisseminationSection data={dissemination} onDrilldown={(entity) => setFilters({ ...filters, entity_name: entity })} />
          <InterestsSection data={interests} />
          <GeographySection data={geography} />
          <LearnerProfileSection data={learners} selected={selectedLearner} onSelect={selectLearner} search={search} setSearch={setSearch} />
        </>
      )}
    </div>
  );
}

export default App;
