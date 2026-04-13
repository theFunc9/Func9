export type Func9State = "VOID" | "LATENT" | "BUILDING" | "SURGING" | "APEX";
export type SignalBias = "BULLISH" | "BEARISH" | "NEUTRAL";

export interface Func9Analysis {
  func9_index: number;
  state: Func9State;
  bias: SignalBias;
  strength: number;
  tx_density: number;
  holder_momentum: number;
  liquidity_pressure: number;
  price_function: number;
  activity_decay: number;
}

export interface SignalEntry {
  name: string;
  score: number;
  weight: number;
}
