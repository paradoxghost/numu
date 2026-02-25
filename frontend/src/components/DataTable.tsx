import { ReactNode } from 'react';

export const DataTable = ({ headers, children }: { headers: string[]; children: ReactNode }) => (
  <table>
    <thead><tr>{headers.map((h) => <th key={h}>{h}</th>)}</tr></thead>
    <tbody>{children}</tbody>
  </table>
);
