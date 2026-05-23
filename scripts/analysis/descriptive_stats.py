"""Reusable descriptive statistics helpers.

The project deliberately starts with transparent descriptive statistics. These
helpers produce the statistical evidence that later dashboard components can
turn into visual storytelling without changing the analytical logic.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class DistributionStats:
    """Core descriptive statistics used throughout the dashboard."""

    count: int
    missing_count: int
    mean: float | None
    median: float | None
    mode: list[float]
    mode_count: int
    q1: float | None
    q3: float | None
    p5: float | None
    p10: float | None
    p90: float | None
    p95: float | None
    iqr: float | None
    std: float | None
    variance: float | None
    min: float | None
    max: float | None
    range: float | None
    coefficient_of_variation: float | None
    skewness: float | None
    skewness_label: str
    lower_fence: float | None
    upper_fence: float | None
    outlier_count: int


def _round(value: float | int | None, digits: int = 4) -> float | None:
    """Round numeric values while preserving missing values."""
    if value is None or pd.isna(value):
        return None
    return round(float(value), digits)


def _clean_numeric(series: pd.Series) -> pd.Series:
    """Convert a series to numeric and drop missing observations."""
    return pd.to_numeric(series, errors="coerce").dropna()


def classify_skewness(skewness: float | None) -> str:
    """Translate skewness into a readable distribution label."""
    if skewness is None or pd.isna(skewness):
        return "insufficient_data"
    if skewness >= 1:
        return "strong_right_skew"
    if skewness >= 0.5:
        return "moderate_right_skew"
    if skewness <= -1:
        return "strong_left_skew"
    if skewness <= -0.5:
        return "moderate_left_skew"
    return "approximately_symmetric"


def summarize_distribution(series: pd.Series) -> dict[str, Any]:
    """Return descriptive statistics and IQR outlier counts for one metric."""
    clean = _clean_numeric(series)
    missing_count = int(pd.to_numeric(series, errors="coerce").isna().sum())

    if clean.empty:
        stats = DistributionStats(
            count=0,
            missing_count=missing_count,
            mean=None,
            median=None,
            mode=[],
            mode_count=0,
            q1=None,
            q3=None,
            p5=None,
            p10=None,
            p90=None,
            p95=None,
            iqr=None,
            std=None,
            variance=None,
            min=None,
            max=None,
            range=None,
            coefficient_of_variation=None,
            skewness=None,
            skewness_label="insufficient_data",
            lower_fence=None,
            upper_fence=None,
            outlier_count=0,
        )
        return asdict(stats)

    q1 = float(clean.quantile(0.25))
    q3 = float(clean.quantile(0.75))
    iqr = q3 - q1
    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr
    outliers = clean[(clean < lower_fence) | (clean > upper_fence)]
    std = float(clean.std(ddof=1)) if clean.count() > 1 else 0.0
    variance = float(clean.var(ddof=1)) if clean.count() > 1 else 0.0
    mean = float(clean.mean())
    coefficient_of_variation = std / mean if mean else None
    modes = clean.mode().sort_values().tolist()
    mode_count = int(clean.value_counts().max()) if not clean.empty else 0
    skewness = float(clean.skew()) if clean.count() >= 3 else None

    stats = DistributionStats(
        count=int(clean.count()),
        missing_count=missing_count,
        mean=_round(mean),
        median=_round(clean.median()),
        mode=[_round(value) for value in modes],
        mode_count=mode_count,
        q1=_round(q1),
        q3=_round(q3),
        p5=_round(clean.quantile(0.05)),
        p10=_round(clean.quantile(0.10)),
        p90=_round(clean.quantile(0.90)),
        p95=_round(clean.quantile(0.95)),
        iqr=_round(iqr),
        std=_round(std),
        variance=_round(variance),
        min=_round(clean.min()),
        max=_round(clean.max()),
        range=_round(clean.max() - clean.min()),
        coefficient_of_variation=_round(coefficient_of_variation),
        skewness=_round(skewness),
        skewness_label=classify_skewness(skewness),
        lower_fence=_round(lower_fence),
        upper_fence=_round(upper_fence),
        outlier_count=int(outliers.count()),
    )
    return asdict(stats)


def iqr_outlier_mask(series: pd.Series) -> pd.Series:
    """Return a boolean mask for observations outside 1.5x IQR fences."""
    clean = pd.to_numeric(series, errors="coerce")
    observed = clean.dropna()

    if observed.empty:
        return pd.Series(False, index=series.index)

    q1 = observed.quantile(0.25)
    q3 = observed.quantile(0.75)
    iqr = q3 - q1
    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    return (clean < lower_fence) | (clean > upper_fence)


def iqr_outlier_records(
    df: pd.DataFrame,
    metric: str,
    context_columns: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Return dashboard-ready player records flagged by IQR fences."""
    context_columns = context_columns or [
        "player",
        "position_group",
        "position",
        "club",
        "league",
        "country",
    ]
    stats = summarize_distribution(df[metric])
    mask = iqr_outlier_mask(df[metric])
    value = pd.to_numeric(df[metric], errors="coerce")
    fields = [column for column in context_columns if column in df.columns]
    records = df.loc[mask, fields].copy()
    records["metric"] = metric
    records["value"] = value.loc[mask]
    records["lower_fence"] = stats["lower_fence"]
    records["upper_fence"] = stats["upper_fence"]
    records["direction"] = np.where(
        records["value"] > stats["upper_fence"],
        "high",
        "low",
    )
    return records.sort_values("value", ascending=False).to_dict(orient="records")


def frequency_distribution(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Return a sorted frequency distribution for a categorical column."""
    counts = (
        df[column]
        .fillna("Unknown")
        .value_counts()
        .rename_axis(column)
        .reset_index(name="players")
        .sort_values(["players", column], ascending=[False, True])
        .reset_index(drop=True)
    )
    total = counts["players"].sum()
    counts["_share"] = counts["players"] / total
    counts["share_pct"] = (counts["_share"] * 100).round(2)
    counts["cumulative_share_pct"] = (counts["_share"].cumsum() * 100).round(2)
    counts["rank"] = counts.index + 1
    return counts.drop(columns="_share")


def top_n_concentration(series: pd.Series, top_n: int) -> dict[str, Any]:
    """Measure how much of a numeric total sits in the top N observations."""
    clean = _clean_numeric(series).sort_values(ascending=False)
    total = clean.sum()

    if clean.empty or total == 0:
        return {"top_n": top_n, "value": None, "share_pct": None}

    value = clean.head(top_n).sum()
    return {
        "top_n": top_n,
        "value": _round(value),
        "share_pct": _round(value / total * 100, 2),
    }


def group_variability(df: pd.DataFrame, group_col: str, metric: str) -> pd.DataFrame:
    """Summarize variability by group for position and league comparisons."""
    rows: list[dict[str, Any]] = []

    for group, group_df in df.groupby(group_col, dropna=False):
        stats = summarize_distribution(group_df[metric])
        rows.append(
            {
                group_col: group if pd.notna(group) else "Unknown",
                "metric": metric,
                "count": stats["count"],
                "mean": stats["mean"],
                "median": stats["median"],
                "std": stats["std"],
                "variance": stats["variance"],
                "iqr": stats["iqr"],
                "coefficient_of_variation": stats["coefficient_of_variation"],
                "range": stats["range"],
            }
        )

    return pd.DataFrame(rows).sort_values(
        ["coefficient_of_variation", "std"],
        ascending=[False, False],
        na_position="last",
    )


def histogram_bins(series: pd.Series, bins: int | list[float] = 8) -> list[dict[str, Any]]:
    """Create histogram-ready bins without creating a visualization."""
    clean = _clean_numeric(series)

    if clean.empty:
        return []

    counts, edges = np.histogram(clean, bins=bins)
    return [
        {
            "bin_start": _round(edges[index], 2),
            "bin_end": _round(edges[index + 1], 2),
            "count": int(count),
        }
        for index, count in enumerate(counts)
    ]


def z_score_flags(series: pd.Series, threshold: float = 2.0) -> pd.Series:
    """Flag high-variability observations using a transparent z-score rule."""
    clean = pd.to_numeric(series, errors="coerce")
    std = clean.std(ddof=1)

    if np.isnan(std) or std == 0:
        return pd.Series(False, index=series.index)

    z_scores = (clean - clean.mean()) / std
    return z_scores.abs() >= threshold
