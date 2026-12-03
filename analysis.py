"""Reproduce the portfolio charts and descriptive statistics from the district-year table."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "seoul_district_year.csv"
FIGURES = ROOT / "figures"

PREDICTORS = {
    "population_cagr_5y_pct": "Five-year population growth (%)",
    "aging_ratio_pct": "Aging ratio (%)",
    "youth_net_migration_per_1000": "Youth net migration per 1,000 residents",
}
OUTCOMES = {
    "median_price_per_m2": "Median price (KRW 10,000/m²)",
    "transaction_count": "Recorded sales (count)",
}
PALETTE = ["#26466d", "#346c87", "#097866", "#995e30", "#843f67"]


def rank_correlation(frame, predictor, outcome):
    return frame[[predictor, outcome]].rank().corr().iloc[0, 1]


def make_figure(data, predictors, outcome, filename):
    fig, axes = plt.subplots(
        1, len(predictors), figsize=(5.4 * len(predictors), 4.5),
        squeeze=False, layout="constrained",
    )
    for axis, predictor in zip(axes[0], predictors):
        for color, (year, group) in zip(PALETTE, data.groupby("year")):
            axis.scatter(group[predictor], group[outcome], s=25, alpha=.74,
                         color=color, label=str(year), linewidths=0)
        rho = rank_correlation(data, predictor, outcome)
        axis.set_title(f"Spearman ρ = {rho:.3f}", loc="left", fontsize=11)
        axis.set_xlabel(PREDICTORS[predictor])
        axis.set_ylabel(OUTCOMES[outcome])
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="y", alpha=.20)
        axis.set_axisbelow(True)
    axes[0, -1].legend(title="Year", frameon=False, fontsize=8)
    if len(predictors) == 1:
        title = f"{PREDICTORS[predictors[0]].split(' (')[0]} and apartment prices"
    else:
        title = f"Demographic indicators and {OUTCOMES[outcome].split(' (')[0].lower()}"
    fig.suptitle(f"{title}\nSeoul, 2020–2024 · 125 district-years", fontsize=13)
    fig.savefig(FIGURES / filename, dpi=180, facecolor="white")
    plt.close(fig)


def main():
    data = pd.read_csv(DATA, dtype={"district_code": str})
    assert not data.isna().any().any()
    by_district = data.groupby("district_code")["year"].agg(list)
    assert len(by_district) == 25 and all(sorted(years) == list(range(2020, 2025))
                                          for years in by_district)
    predictors = [col for col in PREDICTORS if col in data]
    outcomes = [col for col in OUTCOMES if col in data]
    columns = predictors + outcomes
    checks = {
        "Pooled district-year": data,
        "Year-demeaned district-year": data[columns] - data.groupby("year")[columns].transform("mean"),
    }
    if len(outcomes) == 2:
        checks["District means over 2020–2024"] = data.groupby("district_code")[columns].mean()
    rows = [
        {"analysis": name, "predictor": predictor, "outcome": outcome,
         "n": len(frame), "spearman_rho": rank_correlation(frame, predictor, outcome)}
        for name, frame in checks.items() for outcome in outcomes for predictor in predictors
    ]
    FIGURES.mkdir(exist_ok=True)
    output = pd.DataFrame(rows)
    output.to_csv(FIGURES / "descriptive_correlations.csv", index=False)
    if len(outcomes) == 1:
        for predictor, filename in zip(predictors, ["population_growth_and_price.png", "aging_and_price.png"]):
            make_figure(data, [predictor], outcomes[0], filename)
    else:
        for outcome in outcomes:
            make_figure(data, predictors, outcome, f"{outcome}_associations.png")
    print(output.to_string(index=False))


if __name__ == "__main__":
    main()
