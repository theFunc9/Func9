from func9.models import Func9Snapshot, Func9Analysis, Func9State, SignalBias
from func9.signals import tx_density, holder_momentum, liquidity_pressure, price_function, activity_decay
from func9.utils.normalizer import weighted_average, func9_level

WEIGHTS = {
    "tx_density":          0.30,
    "holder_momentum":     0.25,
    "liquidity_pressure":  0.20,
    "price_function":      0.15,
    "activity_decay":      0.10,
}


class Func9Engine:
    def analyze(self, snap: Func9Snapshot) -> Func9Analysis:
        td  = tx_density.calculate(snap)
        hm  = holder_momentum.calculate(snap)
        lp  = liquidity_pressure.calculate(snap)
        pf  = price_function.calculate(snap)
        ad  = activity_decay.calculate(snap)

        scores = {
            "tx_density":         td,
            "holder_momentum":    hm,
            "liquidity_pressure": lp,
            "price_function":     pf,
            "activity_decay":     ad,
        }

        index = weighted_average(scores, WEIGHTS)

        level = func9_level(index)
        state = Func9State(level)

        # bias: holder momentum (organic) + liquidity pressure (order book)
        bias_score = hm * 0.60 + lp * 0.40
        if bias_score >= 55.0:
            bias = SignalBias.BULLISH
        elif bias_score <= 45.0:
            bias = SignalBias.BEARISH
        else:
            bias = SignalBias.NEUTRAL

        strength = abs(index - 50.0) / 50.0

        return Func9Analysis(
            func9_index=round(index, 2),
            state=state,
            bias=bias,
            strength=round(strength, 3),
            tx_density=round(td, 2),
            holder_momentum=round(hm, 2),
            liquidity_pressure=round(lp, 2),
            price_function=round(pf, 2),
            activity_decay=round(ad, 2),
        )
