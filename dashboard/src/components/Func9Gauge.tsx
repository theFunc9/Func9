import { RadialBarChart, RadialBar, PolarAngleAxis } from "recharts";
import { Func9Analysis } from "../types";

interface Props {
  analysis: Func9Analysis;
}

const STATE_COLOR: Record<string, string> = {
  VOID:     "#1e3a5f",
  LATENT:   "#1d4ed8",
  BUILDING: "#3b82f6",
  SURGING:  "#60a5fa",
  APEX:     "#93c5fd",
};

export default function Func9Gauge({ analysis }: Props) {
  const color = STATE_COLOR[analysis.state] ?? "#3b82f6";
  const data = [{ value: analysis.func9_index, fill: color }];

  return (
    <div style={{ textAlign: "center" }}>
      <RadialBarChart
        width={240}
        height={240}
        cx={120}
        cy={120}
        innerRadius={80}
        outerRadius={110}
        startAngle={180}
        endAngle={0}
        data={data}
      >
        <PolarAngleAxis type="number" domain={[0, 100]} tick={false} />
        <RadialBar dataKey="value" cornerRadius={6} background />
      </RadialBarChart>
      <div style={{ marginTop: -60, fontSize: 32, fontWeight: 700, color }}>
        {analysis.func9_index.toFixed(1)}
      </div>
      <div style={{ fontSize: 14, color: "#94a3b8", marginTop: 4 }}>
        {analysis.state} · {analysis.bias}
      </div>
    </div>
  );
}
