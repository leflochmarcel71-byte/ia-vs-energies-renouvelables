"""Benchmark: AI stocks vs renewable-energy stocks vs the S&P 500 (monthly closes, 5 years)."""
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

GROUPS = {"AIQ": "IA", "NVDA": "IA", "ICLN": "Renouvelables", "FSLR": "Renouvelables",
          "NEE": "Renouvelables", "SPY": "Marché"}


def metrics(prices: pd.DataFrame) -> pd.DataFrame:
    rets = prices.pct_change().dropna()
    years = len(rets) / 12
    total = prices.iloc[-1] / prices.iloc[0] - 1
    cagr = (1 + total) ** (1 / years) - 1
    vol = rets.std() * np.sqrt(12)
    drawdown = (prices / prices.cummax() - 1).min()
    return pd.DataFrame({
        "Groupe": pd.Series(GROUPS),
        "Perf. totale": total,
        "Perf. annualisée": cagr,
        "Volatilité ann.": vol,
        "Rendement/risque": cagr / vol,  # shortcut: no risk-free rate, use a real Sharpe if rates matter
        "Pire baisse": drawdown,
    }).loc[prices.columns]


def self_check():
    p = pd.DataFrame({"X": [100.0, 50.0, 100.0]})
    m = metrics(p)
    assert abs(m.loc["X", "Perf. totale"]) < 1e-12
    assert abs(m.loc["X", "Pire baisse"] + 0.5) < 1e-12


def main():
    self_check()
    prices = pd.read_csv("data/prices_monthly.csv", index_col="date")
    table = metrics(prices).sort_values("Perf. annualisée", ascending=False)
    pct = ["Perf. totale", "Perf. annualisée", "Pire baisse"]
    shown = table.copy()
    shown[pct] = shown[pct].map(lambda x: f"{x:+.1%}")
    shown["Volatilité ann."] = shown["Volatilité ann."].map(lambda x: f"{x:.1%}")
    shown["Rendement/risque"] = shown["Rendement/risque"].map(lambda x: f"{x:.2f}")
    print(shown.to_markdown() if "--md" in sys.argv else shown.to_string())

    print("\nCorrélation des rendements mensuels :")
    print(prices.pct_change().dropna().corr().round(2).to_string())

    base100 = prices / prices.iloc[0] * 100
    colors = {"IA": "#2563eb", "Renouvelables": "#16a34a", "Marché": "#6b7280"}
    styles = {"AIQ": "-", "NVDA": "--", "ICLN": "-", "FSLR": "--", "NEE": ":", "SPY": "-"}
    fig, ax = plt.subplots(figsize=(10, 5.5))
    for t in base100.columns:
        ax.plot(base100.index, base100[t], styles[t], color=colors[GROUPS[t]], label=f"{t} ({GROUPS[t]})")
    ax.set_yscale("log")
    ax.set_yticks([40, 60, 100, 200, 400, 600])
    ax.yaxis.set_major_formatter(plt.ScalarFormatter())
    ax.yaxis.set_minor_formatter(plt.NullFormatter())
    ax.set_title("IA vs énergies renouvelables : 100 investis en déc. 2021 (échelle log)")
    ax.set_xticks(base100.index[::6])
    ax.tick_params(axis="x", rotation=45)
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig("chart.png", dpi=150)


if __name__ == "__main__":
    main()
