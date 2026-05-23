"""Generate the descriptive statistics and analytical insight layer.

Outputs are intentionally JSON-first so the future dashboard can consume the
same analytical evidence that powers the markdown report.
"""

from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from typing import Any

import pandas as pd

from scripts.analysis.descriptive_stats import (
    frequency_distribution,
    group_variability,
    histogram_bins,
    iqr_outlier_records,
    summarize_distribution,
    top_n_concentration,
)
from scripts.analysis.insight_engine import build_executive_insights, build_markdown_report
from scripts.utils.paths import DASHBOARD_DATA_DIR, DOCS_DIR, PROCESSED_DATA_DIR

LOGGER = logging.getLogger(__name__)

PLAYER_MASTER_PATH = PROCESSED_DATA_DIR / "player_master.csv"
REPORT_PATH = DOCS_DIR / "descriptive_analysis_report.md"

OUTPUT_FILES = {
    "statistical_summary": PROCESSED_DATA_DIR / "statistical_summary.json",
    "league_distribution": PROCESSED_DATA_DIR / "league_distribution.json",
    "age_distribution": PROCESSED_DATA_DIR / "age_distribution.json",
    "experience_analysis": PROCESSED_DATA_DIR / "experience_analysis.json",
    "market_value_analysis": PROCESSED_DATA_DIR / "market_value_analysis.json",
    "outlier_report": PROCESSED_DATA_DIR / "outlier_report.json",
    "executive_insights": PROCESSED_DATA_DIR / "executive_insights.json",
}

NUMERIC_METRICS = [
    "age",
    "caps",
    "goals",
    "minutes_played",
    "height_cm",
    "market_value_eur",
    "google_trends_score",
    "goals_per_cap",
    "minutes_per_cap",
]

DISPLAY_STAT_KEYS = [
    "mean",
    "median",
    "q1",
    "q3",
    "p10",
    "p90",
    "std",
    "range",
    "iqr",
    "coefficient_of_variation",
    "min",
    "max",
]

REQUIRED_COLUMNS = [
    "player",
    "position",
    "position_group",
    "age",
    "club",
    "league",
    "league_country",
    "country",
    "market_value_eur",
    "caps",
    "goals",
    "minutes_played",
    "height_cm",
    "preferred_foot",
    "google_trends_score",
    "experience_tier",
    "age_band",
]


def configure_logging() -> None:
    """Configure basic logging for the analysis pipeline."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def json_safe(value: Any) -> Any:
    """Recursively convert pandas/numpy values to strict JSON values."""
    if isinstance(value, dict):
        return {str(key): json_safe(item) for key, item in value.items()}
    if isinstance(value, list):
        return [json_safe(item) for item in value]
    if isinstance(value, tuple):
        return [json_safe(item) for item in value]
    if isinstance(value, pd.DataFrame):
        return json_safe(value.to_dict(orient="records"))
    if isinstance(value, pd.Series):
        return json_safe(value.tolist())
    if pd.isna(value):
        return None
    if hasattr(value, "item"):
        return value.item()
    return value


def format_metric_value(metric: str, value: Any) -> str:
    """Format metric values for dashboard labels and report copy."""
    if value is None or pd.isna(value):
        return "N/A"

    if metric == "market_value_eur":
        return f"EUR {float(value) / 1_000_000:.1f}M"
    if metric == "height_cm":
        return f"{float(value):.0f} cm"
    if metric == "age":
        return f"{float(value):.1f} years"
    if metric == "google_trends_score":
        return f"{float(value):.1f}/100"
    if metric in {"goals_per_cap", "minutes_per_cap", "coefficient_of_variation"}:
        return f"{float(value):.2f}"
    if metric in {"caps", "goals", "minutes_played"}:
        return f"{float(value):.1f}"
    return f"{float(value):.2f}"


def display_summary(metric: str, stats: dict[str, Any]) -> dict[str, str]:
    """Create display-ready labels for common descriptive statistics."""
    formatted = {}
    for key in DISPLAY_STAT_KEYS:
        if key not in stats:
            continue
        formatted[key] = format_metric_value(
            "coefficient_of_variation" if key == "coefficient_of_variation" else metric,
            stats.get(key),
        )
    formatted["mode"] = (
        ", ".join(format_metric_value(metric, value) for value in stats.get("mode", []))
        if stats.get("mode")
        else "N/A"
    )
    return formatted


def write_json(path, payload: dict[str, Any]) -> None:
    """Write strict, pretty JSON output."""
    path.write_text(
        json.dumps(json_safe(payload), indent=2, allow_nan=False),
        encoding="utf-8",
    )
    LOGGER.info("Wrote %s", path)


def write_dashboard_json(file_name: str, payload: dict[str, Any]) -> None:
    """Mirror analysis JSON into the static dashboard data directory."""
    DASHBOARD_DATA_DIR.mkdir(parents=True, exist_ok=True)
    write_json(DASHBOARD_DATA_DIR / file_name, payload)


def load_player_master(path=PLAYER_MASTER_PATH) -> pd.DataFrame:
    """Load and validate the processed analytical dataset."""
    if not path.exists():
        raise FileNotFoundError(
            f"Processed dataset not found at {path}. Run scripts.clean.run_preprocessing first."
        )

    df = pd.read_csv(path)
    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(df.columns))

    if missing_columns:
        raise ValueError(f"Processed dataset is missing required columns: {missing_columns}")

    LOGGER.info("Loaded player master with %s rows and %s columns.", *df.shape)
    return df


def metadata(section: str, row_count: int) -> dict[str, Any]:
    """Common metadata block for dashboard-ready analytical outputs."""
    return {
        "section": section,
        "dataset": "data/processed/player_master.csv",
        "row_count": row_count,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "analysis_type": "descriptive_statistics",
        "sample_data_notice": (
            "Current enrichment fields are realistic placeholders until verified sources are added."
        ),
    }


def build_statistical_summary(df: pd.DataFrame) -> dict[str, Any]:
    """Build broad descriptive statistics for every numeric and categorical field."""
    numeric_summary = {
        metric: summarize_distribution(df[metric])
        for metric in NUMERIC_METRICS
        if metric in df.columns
    }
    categorical_summary = {
        column: frequency_distribution(df, column).to_dict(orient="records")
        for column in [
            "position_group",
            "position",
            "league",
            "country",
            "preferred_foot",
            "age_band",
            "experience_tier",
        ]
    }
    position_variability = {
        metric: group_variability(df, "position_group", metric).to_dict(orient="records")
        for metric in ["age", "caps", "market_value_eur", "minutes_played"]
    }

    return {
        "metadata": metadata("statistical_summary", len(df)),
        "numeric_summary": numeric_summary,
        "numeric_summary_display": {
            metric: display_summary(metric, stats) for metric, stats in numeric_summary.items()
        },
        "frequency_distributions": categorical_summary,
        "position_variability": position_variability,
        "analytical_questions_supported": [
            "Is the squad statistically young?",
            "Is player experience evenly distributed?",
            "Are there extreme outliers?",
            "Is there league concentration?",
            "Which positions have the highest variability?",
            "Is market value concentrated around a few players?",
        ],
    }


def build_league_distribution(df: pd.DataFrame) -> dict[str, Any]:
    """Build league concentration and distribution output."""
    league_df = df.copy()
    if "league_country" not in league_df.columns:
        league_df["league_country"] = league_df["league"] + " (" + league_df["country"] + ")"

    distribution = (
        frequency_distribution(league_df, "league_country")
        .rename(columns={"league_country": "league"})
        .to_dict(orient="records")
    )
    country_distribution = frequency_distribution(df, "country").to_dict(orient="records")

    def top_share(n: int) -> dict[str, Any]:
        players = sum(row["players"] for row in distribution[:n])
        return {
            "top_n": n,
            "players": int(players),
            "share_pct": round(players / len(df) * 100, 2),
        }

    return {
        "metadata": {
            **metadata("league_distribution", len(df)),
            "league_count": int(league_df["league_country"].nunique()),
            "raw_league_name_count": int(df["league"].nunique()),
            "country_count": int(df["country"].nunique()),
        },
        "distribution": distribution,
        "country_distribution": country_distribution,
        "concentration": {
            "top_1": top_share(1),
            "top_2": top_share(2),
            "top_3": top_share(3),
        },
        "interpretation": {
            "headline": "League representation is concentrated but still internationally spread.",
            "analytical_use": (
                "Use frequency and cumulative share to show whether the squad depends on a "
                "small number of league environments."
            ),
        },
    }


def build_age_distribution(df: pd.DataFrame) -> dict[str, Any]:
    """Build age distribution, bins, and youth interpretation output."""
    stats = summarize_distribution(df["age"])
    under_25 = int((df["age"] < 25).sum())
    age_structure = {
        "under_21_count": int((df["age"] <= 21).sum()),
        "under_25_count": under_25,
        "under_25_share_pct": round(under_25 / len(df) * 100, 2),
        "age_band_distribution": frequency_distribution(df, "age_band").to_dict(orient="records"),
    }

    return {
        "metadata": metadata("age_distribution", len(df)),
        "summary": stats,
        "display": display_summary("age", stats),
        "histogram_bins": histogram_bins(df["age"], bins=[18, 21, 24, 27, 30, 33, 36, 39]),
        "age_structure": age_structure,
        "outliers": iqr_outlier_records(df, "age"),
        "interpretation": {
            "headline": "The squad has youth in the lower tail but is centered around prime age.",
            "answer": (
                "The median age and IQR suggest a mixed age profile rather than a uniformly young squad."
            ),
        },
    }


def build_experience_analysis(df: pd.DataFrame) -> dict[str, Any]:
    """Build caps, goals, and minutes-based experience analysis."""
    caps_summary = summarize_distribution(df["caps"])
    goals_summary = summarize_distribution(df["goals"])
    minutes_summary = summarize_distribution(df["minutes_played"])
    tier_distribution = frequency_distribution(df, "experience_tier").to_dict(orient="records")

    return {
        "metadata": metadata("experience_analysis", len(df)),
        "caps_summary": caps_summary,
        "caps_display": display_summary("caps", caps_summary),
        "goals_summary": goals_summary,
        "goals_display": display_summary("goals", goals_summary),
        "minutes_summary": minutes_summary,
        "minutes_display": display_summary("minutes_played", minutes_summary),
        "experience_tier_distribution": tier_distribution,
        "experience_outliers": iqr_outlier_records(df, "caps"),
        "goals_outliers": iqr_outlier_records(df, "goals"),
        "minutes_outliers": iqr_outlier_records(df, "minutes_played"),
        "position_variability": group_variability(df, "position_group", "caps").to_dict(
            orient="records"
        ),
        "interpretation": {
            "headline": "Experience is uneven and seniority is concentrated.",
            "answer": (
                "The mean-median gap, high coefficient of variation, and caps outliers indicate "
                "that experience is not evenly distributed."
            ),
        },
    }


def build_market_value_analysis(df: pd.DataFrame) -> dict[str, Any]:
    """Build market-value distribution and concentration output."""
    observed = df.dropna(subset=["market_value_eur"]).copy()
    observed = observed.sort_values("market_value_eur", ascending=False)
    market_summary = summarize_distribution(df["market_value_eur"])
    top_players = observed[
        ["player", "position_group", "club", "league", "country", "market_value_eur"]
    ].head(10)

    return {
        "metadata": {
            **metadata("market_value_analysis", len(df)),
            "observed_market_values": int(observed["market_value_eur"].count()),
            "missing_market_values": int(df["market_value_eur"].isna().sum()),
        },
        "summary": market_summary,
        "display": display_summary("market_value_eur", market_summary),
        "histogram_bins_eur_millions": histogram_bins(
            df["market_value_eur"].dropna() / 1_000_000,
            bins=[0, 10, 25, 50, 75, 100, 125, 150],
        ),
        "concentration": {
            "top_1": top_n_concentration(df["market_value_eur"], 1),
            "top_3": top_n_concentration(df["market_value_eur"], 3),
            "top_5": top_n_concentration(df["market_value_eur"], 5),
        },
        "top_players": top_players.to_dict(orient="records"),
        "market_value_outliers": iqr_outlier_records(df, "market_value_eur"),
        "interpretation": {
            "headline": "Market value is concentrated in the upper tail.",
            "answer": (
                "The mean exceeds the median and the distribution is right-skewed, so top-player "
                "share is essential context for market-value storytelling."
            ),
        },
    }


def build_outlier_report(df: pd.DataFrame) -> dict[str, Any]:
    """Build an aggregate outlier report across all analytical numeric metrics."""
    metric_reports = {}
    total_records = 0

    for metric in NUMERIC_METRICS:
        if metric not in df.columns:
            continue
        stats = summarize_distribution(df[metric])
        records = iqr_outlier_records(df, metric)
        total_records += len(records)
        metric_reports[metric] = {
            "summary": {
                "lower_fence": stats["lower_fence"],
                "upper_fence": stats["upper_fence"],
                "outlier_count": len(records),
            },
            "records": records,
        }

    return {
        "metadata": {
            **metadata("outlier_report", len(df)),
            "method": "IQR fence",
            "rule": "Values below Q1 - 1.5*IQR or above Q3 + 1.5*IQR are flagged.",
            "total_outlier_records": total_records,
        },
        "metrics": metric_reports,
        "interpretation": {
            "headline": "Outlier flags identify the players most likely to drive the story.",
            "analytical_use": (
                "Use these records for annotation and explanation, not automatic exclusion."
            ),
        },
    }


def main() -> None:
    """Run the descriptive analysis layer and write all outputs."""
    configure_logging()
    df = load_player_master()
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    statistical_summary = build_statistical_summary(df)
    league_distribution = build_league_distribution(df)
    age_distribution = build_age_distribution(df)
    experience_analysis = build_experience_analysis(df)
    market_value_analysis = build_market_value_analysis(df)
    outlier_report = build_outlier_report(df)
    executive_insights = build_executive_insights(
        statistical_summary,
        league_distribution,
        age_distribution,
        experience_analysis,
        market_value_analysis,
        outlier_report,
    )

    outputs = {
        "statistical_summary": statistical_summary,
        "league_distribution": league_distribution,
        "age_distribution": age_distribution,
        "experience_analysis": experience_analysis,
        "market_value_analysis": market_value_analysis,
        "outlier_report": outlier_report,
        "executive_insights": executive_insights,
    }

    for name, payload in outputs.items():
        write_json(OUTPUT_FILES[name], payload)
        write_dashboard_json(OUTPUT_FILES[name].name, payload)

    report = build_markdown_report(
        executive_insights,
        age_distribution,
        experience_analysis,
        league_distribution,
        market_value_analysis,
        outlier_report,
    )
    REPORT_PATH.write_text(report, encoding="utf-8")
    LOGGER.info("Wrote %s", REPORT_PATH)


if __name__ == "__main__":
    main()
