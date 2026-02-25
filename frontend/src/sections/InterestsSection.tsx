import { Bar, BarChart, Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import { ChartCard } from '../components/ChartCard';
import { EmptyState } from '../components/EmptyState';
import { InterestsData } from '../types';

export const InterestsSection = ({ data }: { data: InterestsData }) => (
  <section className="card">
    <h2>2) Interest & Strategy Insights</h2>
    {!data.track_demand.length ? <EmptyState message="No interests/challenges records under current filters." /> : (
      <div className="chart-row">
        <ChartCard title="Track Demand"><ResponsiveContainer width="100%" height={240}><PieChart><Pie data={data.track_demand} dataKey="count" nameKey="track" outerRadius={85} /><Tooltip /></PieChart></ResponsiveContainer></ChartCard>
        <ChartCard title="Challenges Distribution"><ResponsiveContainer width="100%" height={240}><BarChart data={data.challenges_distribution}><XAxis dataKey="challenge" /><YAxis /><Tooltip /><Bar dataKey="count" fill="#EF4444" /></BarChart></ResponsiveContainer></ChartCard>
      </div>
    )}
  </section>
);
