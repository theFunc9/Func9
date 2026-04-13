import { Radar, RadarChart, PolarGrid, PolarAngleAxis, ResponsiveContainer } from "recharts";
import { Func9Analysis } from "../types";

interface Props {
  analysis: Func9Analysis;
}

export default function SignalRadar({ analysis }: Props) {
  const data = [
    { signal: "TX Density",    score: analysis.tx_density },
    { signal: "Holder Mom.",   score: analysis.holder_momentum },
    { signal: "Liq. Pressure", score: analysis.liquidity_pressure },
    { signal: "Price Func.",   score: analysis.price_function },
    { signal: "Activity",      score: analysis.activity_decay },
  ];

  return (
    <ResponsiveContainer width="100%" height={260}>
      <RadarChart data={data}>
        <PolarGrid stroke="#1e3a5f" />
        <PolarAngleAxis dataKey="signal" tick={{ fill: "#94a3b8", fontSize: 12 }} />
        <Radar
          dataKey="score"
          stroke="#3b82f6"
          fill="#3b82f6"
          fillOpacity={0.25}
        />
      </RadarChart>
    </ResponsiveContainer>
  );
}
