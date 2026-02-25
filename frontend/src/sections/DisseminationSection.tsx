import { Bar, BarChart, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import { ChartCard } from '../components/ChartCard';
import { EmptyState } from '../components/EmptyState';
import { DisseminationData } from '../types';

export const DisseminationSection = ({ data, onDrilldown }: { data: DisseminationData; onDrilldown: (entity: string) => void }) => (
  <section className="card">
    <h2>1) Dissemination Performance</h2>
    {!data.registrations_by_channel.length ? <EmptyState message="No dissemination records under current filters." /> : (
      <>
        <div className="chart-row">
          <ChartCard title="Registrations by Channel">
            <ResponsiveContainer width="100%" height={240}><BarChart data={data.registrations_by_channel}><XAxis dataKey="channel" /><YAxis /><Tooltip /><Bar dataKey="count" fill="#335DFF" /></BarChart></ResponsiveContainer>
          </ChartCard>
          <ChartCard title="Registrations Over Time">
            <ResponsiveContainer width="100%" height={240}><LineChart data={data.registrations_over_time}><XAxis dataKey="date" /><YAxis /><Tooltip /><Line dataKey="count" stroke="#00A06B" /></LineChart></ResponsiveContainer>
          </ChartCard>
        </div>
        <h4>Top entities</h4>
        <div className="pill-grid">
          {data.top_entities.slice(0, 12).map((r) => <button key={r.entity_name} onClick={() => onDrilldown(r.entity_name)}>{r.entity_name} ({r.count})</button>)}
        </div>
      </>
    )}
  </section>
);
