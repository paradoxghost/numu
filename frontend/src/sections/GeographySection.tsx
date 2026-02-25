import { Bar, BarChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import { ChartCard } from '../components/ChartCard';
import { EmptyState } from '../components/EmptyState';
import { GeographyData } from '../types';

export const GeographySection = ({ data }: { data: GeographyData }) => (
  <section className="card">
    <h2>3) Geographic Insights</h2>
    {!data.regional_distribution.length ? <EmptyState message="No geography records under current filters." /> : (
      <div className="chart-row">
        <ChartCard title="Regional Distribution"><ResponsiveContainer width="100%" height={240}><BarChart data={data.regional_distribution}><XAxis dataKey="region" /><YAxis /><Tooltip /><Bar dataKey="count" fill="#0EA5E9" /></BarChart></ResponsiveContainer></ChartCard>
        <ChartCard title="Underrepresented Regions"><ul>{data.underrepresented_regions.map((r) => <li key={r.region}>{r.region}: {r.count} (gap {r.gap_score})</li>)}</ul></ChartCard>
      </div>
    )}
  </section>
);
