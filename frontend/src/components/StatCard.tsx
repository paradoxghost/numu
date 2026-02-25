export const StatCard = ({ label, value }: { label: string; value: string | number }) => (
  <div className="stat-card"><strong>{value}</strong><span>{label}</span></div>
);
