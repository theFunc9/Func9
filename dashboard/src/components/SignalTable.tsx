import { Func9Analysis, SignalEntry } from "../types";

interface Props {
  analysis: Func9Analysis;
}

export default function SignalTable({ analysis }: Props) {
  const signals: SignalEntry[] = [
    { name: "tx_density",         score: analysis.tx_density,          weight: 0.30 },
    { name: "holder_momentum",    score: analysis.holder_momentum,     weight: 0.25 },
    { name: "liquidity_pressure", score: analysis.liquidity_pressure,  weight: 0.20 },
    { name: "price_function",     score: analysis.price_function,      weight: 0.15 },
    { name: "activity_decay",     score: analysis.activity_decay,      weight: 0.10 },
  ];

  return (
    <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 13 }}>
      <thead>
        <tr style={{ color: "#64748b" }}>
          <th style={{ textAlign: "left", padding: "4px 8px" }}>Signal</th>
          <th style={{ textAlign: "right", padding: "4px 8px" }}>Weight</th>
          <th style={{ textAlign: "right", padding: "4px 8px" }}>Score</th>
          <th style={{ padding: "4px 8px" }}>Bar</th>
        </tr>
      </thead>
      <tbody>
        {signals.map((s) => (
          <tr key={s.name} style={{ borderTop: "1px solid #0f172a" }}>
            <td style={{ padding: "6px 8px", color: "#cbd5e1", fontFamily: "monospace" }}>
              {s.name}
            </td>
            <td style={{ textAlign: "right", padding: "6px 8px", color: "#475569" }}>
              {(s.weight * 100).toFixed(0)}%
            </td>
            <td style={{ textAlign: "right", padding: "6px 8px", color: "#3b82f6", fontWeight: 600 }}>
              {s.score.toFixed(1)}
            </td>
            <td style={{ padding: "6px 8px", width: 120 }}>
              <div style={{ background: "#0f172a", borderRadius: 4, height: 8 }}>
                <div
                  style={{
                    width: `${s.score}%`,
                    background: "#1d4ed8",
                    borderRadius: 4,
                    height: 8,
                  }}
                />
              </div>
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
