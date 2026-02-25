import { ReactNode } from 'react';

export const ChartCard = ({ title, children }: { title: string; children: ReactNode }) => (
  <div>
    <h4>{title}</h4>
    {children}
  </div>
);
