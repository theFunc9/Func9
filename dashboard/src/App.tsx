import { useState } from "react";
import Func9Gauge from "./components/Func9Gauge";
import SignalRadar from "./components/SignalRadar";
import SignalTable from "./components/SignalTable";
import { Func9Analysis } from "./types";

const MOCK: Func9Analysis = {
  func9_index: 74.3,
  state: "SURGING",
  bias: "BULLISH",
  strength: 0.486,
  tx_density: 82.5,
  holder_momentum: 70.0,
  liquidity_pressure: 71.4,
  price_function: 73.8,
  activity_decay: 76.9,
};

export default function App() {
  const [data] = useState<Func9Analysis>(MOCK);

  return (
    <div
      style={{
        background: "#020817",
        minHeight: "100vh",
        color: "#e2e8f0",
        fontFamily: "Inter, system-ui, sans-serif",
        padding: "32px",
      }}
    >
      <div style={{ maxWidth: 900, margin: "0 auto" }}>
        <div style={{ marginBottom: 32 }}>
          <h1 style={{ fontSize: 22, fontWeight: 700, color: "#eff6ff", margin: 0 }}>
            Func9
          </h1>
          <p style={{ color: "#475569", margin: "4px 0 0", fontSize: 13 }}>
            Token Network Activity Intelligence Engine
          </p>
        </div>

        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 24, marginBottom: 24 }}>
          <div
            style={{
              background: "#0f172a",
              borderRadius: 12,
              padding: 24,
              border: "1px solid #1e293b",
            }}
          >
            <div style={{ fontSize: 12, color: "#475569", marginBottom: 16, textTransform: "uppercase", letterSpacing: 1 }}>
              Func9 Index
            </div>
            <Func9Gauge analysis={data} />
          </div>

          <div
            style={{
              background: "#0f172a",
              borderRadius: 12,
              padding: 24,
              border: "1px solid #1e293b",
            }}
          >
            <div style={{ fontSize: 12, color: "#475569", marginBottom: 8, textTransform: "uppercase", letterSpacing: 1 }}>
              Signal Radar
            </div>
            <SignalRadar analysis={data} />
          </div>
        </div>

        <div
          style={{
            background: "#0f172a",
            borderRadius: 12,
            padding: 24,
            border: "1px solid #1e293b",
          }}
        >
          <div style={{ fontSize: 12, color: "#475569", marginBottom: 16, textTransform: "uppercase", letterSpacing: 1 }}>
            Signal Breakdown
          </div>
          <SignalTable analysis={data} />
        </div>
      </div>
    </div>
  );
}
