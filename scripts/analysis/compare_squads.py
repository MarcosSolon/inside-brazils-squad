"""Comparative squad analysis for Brazil era storytelling.

This module turns single-squad descriptive analysis into a historical comparison
layer. It is still descriptive only: the outputs quantify structural shifts
without ranking players or predicting outcomes.
"""

from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from scripts.analysis.descriptive_stats import frequency_distribution, summarize_distribution
from scripts.clean.build_player_master import (
    add_analytical_features,
    coerce_numeric_columns,
    standardize_categorical_columns,
    validate_required_columns,
)
from scripts.clean.schema import RAW_REQUIRED_COLUMNS
from scripts.utils.paths import (
    DASHBOARD_DATA_DIR,
    HISTORICAL_RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    RAW_DATA_DIR,
)

LOGGER = logging.getLogger(__name__)

CURRENT_METADATA = {
    "squad_id": "bra_2026_ancelotti",
    "squad_label": "Brazil Current Squad",
    "era": "Ancelotti era",
    "coach": "Carlo Ancelotti",
    "reference_date": "2026-05-18",
}

HISTORICAL_FILES = [
    HISTORICAL_RAW_DATA_DIR / "brazil_2022_world_cup_squad.csv",
    HISTORICAL_RAW_DATA_DIR / "brazil_2023_diniz_squad.csv",
]

EUROPEAN_COUNTRIES = {
    "England",
    "France",
    "Germany",
    "Italy",
    "Netherlands",
    "Portugal",
    "Russia",
    "Spain",
    "Turkey",
}


def configure_logging() -> None:
    """Configure basic logging for local comparative runs."""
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


def write_json(path: Path, payload: dict[str, Any]) -> None:
    """Write strict JSON to disk."""
    path.write_text(json.dumps(json_safe(payload), indent=2, allow_nan=False), encoding="utf-8")
    LOGGER.info("Wrote %s", path)


def metadata(section: str, row_count: int) -> dict[str, Any]:
    """Common metadata for comparative outputs."""
    return {
        "section": section,
        "analysis_type": "comparative_descriptive_statistics",
        "row_count": row_count,
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "sample_data_notice": (
            "Roster identities use published squad lists; enrichment values are sample inputs "
            "until verified field-level sources are added."
        ),
    }


def load_current_squad() -> pd.DataFrame:
    """Load the current squad raw file and attach comparison metadata."""
    current_path = RAW_DATA_DIR / "brazil_latest_callup.csv"
    df = pd.read_csv(current_path, dtype="string", keep_default_na=True)

    for column, value in CURRENT_METADATA.items():
        df[column] = value

    return df


def load_historical_squads() -> pd.DataFrame:
    """Load historical raw snapshots with embedded squad metadata."""
    frames = []
    for path in HISTORICAL_FILES:
        LOGGER.info("Reading historical squad file: %s", path)
        frames.append(pd.read_csv(path, dtype="string", keep_default_na=True))
    return pd.concat(frames, ignore_index=True)


def build_comparative_player_master() -> pd.DataFrame:
    """Combine and standardize all squads into one comparative player table."""
    raw = pd.concat([load_historical_squads(), load_current_squad()], ignore_index=True)
    validate_required_columns(raw)

    metadata_columns = ["squad_id", "squad_label", "era", "coach", "reference_date"]
    working = raw[metadata_columns + RAW_REQUIRED_COLUMNS].copy()
    working, _ = coerce_numeric_columns(working)
    working = standardize_categorical_columns(working)
    working = add_analytical_features(working)
    working["league_country"] = working["league"] + " (" + working["country"] + ")"
    working["is_european_club"] = working["country"].isin(EUROPEAN_COUNTRIES)
    working["squad_order"] = working["squad_id"].map(
        {
            "bra_2022_wc": 1,
            "bra_2023_diniz": 2,
            "bra_2026_ancelotti": 3,
        }
    )
    working = working.sort_values(["squad_order", "position_group", "player"]).reset_index(
        drop=True
    )
    LOGGER.info("Built comparative player master with %s rows.", len(working))
    return working


def share(mask: pd.Series, denominator: int) -> float:
    """Return a percentage share with zero-safe handling."""
    if denominator == 0:
        return 0.0
    return round(float(mask.sum() / denominator * 100), 2)


def top_n_league_share(group: pd.DataFrame, n: int = 2) -> float:
    """Measure league concentration using league-country labels."""
    counts = group["league_country"].value_counts()
    if counts.empty:
        return 0.0
    return round(float(counts.head(n).sum() / len(group) * 100), 2)


def summarize_squad(group: pd.DataFrame) -> dict[str, Any]:
    """Create one row of squad-level comparative metrics."""
    age = summarize_distribution(group["age"])
    caps = summarize_distribution(group["caps"])
    market = summarize_distribution(group["market_value_eur"])
    market_total = float(pd.to_numeric(group["market_value_eur"], errors="coerce").sum())
    league_distribution = frequency_distribution(group, "league_country")
    top_league = league_distribution.iloc[0].to_dict()

    return {
        "squad_id": group["squad_id"].iloc[0],
        "squad_label": group["squad_label"].iloc[0],
        "era": group["era"].iloc[0],
        "coach": group["coach"].iloc[0],
        "reference_date": group["reference_date"].iloc[0],
        "players": int(len(group)),
        "average_age": age["mean"],
        "median_age": age["median"],
        "under_25_share_pct": share(group["age"] < 25, len(group)),
        "average_caps": caps["mean"],
        "median_caps": caps["median"],
        "caps_coefficient_of_variation": caps["coefficient_of_variation"],
        "caps_iqr": caps["iqr"],
        "rookie_share_pct": share(group["caps"] <= 5, len(group)),
        "veteran_share_pct": share(group["caps"] >= 50, len(group)),
        "market_value_total_eur": round(market_total, 2),
        "market_value_mean_eur": market["mean"],
        "market_value_median_eur": market["median"],
        "market_value_skewness": market["skewness"],
        "league_count": int(group["league_country"].nunique()),
        "top_league": top_league["league_country"],
        "top_league_share_pct": top_league["share_pct"],
        "top_two_league_share_pct": top_n_league_share(group, 2),
        "european_club_share_pct": share(group["is_european_club"], len(group)),
        "domestic_club_share_pct": share(group["is_domestic_club"], len(group)),
    }


def squad_summaries(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Return ordered squad-level summaries."""
    rows = [
        summarize_squad(group)
        for _, group in df.sort_values("squad_order").groupby("squad_id", sort=False)
    ]
    return rows


def current_vs_baseline(summaries: list[dict[str, Any]], baseline_id: str) -> dict[str, Any]:
    """Calculate current squad deltas against a historical baseline."""
    lookup = {row["squad_id"]: row for row in summaries}
    current = lookup["bra_2026_ancelotti"]
    baseline = lookup[baseline_id]
    metrics = [
        "average_age",
        "median_age",
        "under_25_share_pct",
        "average_caps",
        "median_caps",
        "caps_coefficient_of_variation",
        "market_value_total_eur",
        "league_count",
        "top_two_league_share_pct",
        "european_club_share_pct",
        "domestic_club_share_pct",
    ]

    return {
        "baseline_squad_id": baseline_id,
        "baseline_label": baseline["squad_label"],
        "comparison_label": f"{current['squad_label']} vs {baseline['squad_label']}",
        "deltas": {
            metric: round(float(current[metric] - baseline[metric]), 4)
            for metric in metrics
            if current.get(metric) is not None and baseline.get(metric) is not None
        },
    }


def build_comparative_summary(df: pd.DataFrame) -> dict[str, Any]:
    """Build dashboard-ready comparative summary output."""
    summaries = squad_summaries(df)
    return {
        "metadata": metadata("comparative_summary", len(df)),
        "squads": summaries,
        "current_vs_2022": current_vs_baseline(summaries, "bra_2022_wc"),
        "current_vs_2023": current_vs_baseline(summaries, "bra_2023_diniz"),
        "headline_metrics": {
            "age_shift_years_vs_2022": current_vs_baseline(summaries, "bra_2022_wc")[
                "deltas"
            ]["average_age"],
            "experience_shift_caps_vs_2022": current_vs_baseline(summaries, "bra_2022_wc")[
                "deltas"
            ]["average_caps"],
            "european_share_shift_vs_2022": current_vs_baseline(summaries, "bra_2022_wc")[
                "deltas"
            ]["european_club_share_pct"],
        },
    }


def build_historical_trends(summary_payload: dict[str, Any]) -> dict[str, Any]:
    """Create chart-ready time-series for comparative dashboard visuals."""
    squads = summary_payload["squads"]
    labels = [row["squad_label"] for row in squads]

    def series(metric: str) -> list[dict[str, Any]]:
        return [
            {
                "squad_id": row["squad_id"],
                "squad_label": row["squad_label"],
                "era": row["era"],
                "value": row[metric],
            }
            for row in squads
        ]

    return {
        "metadata": metadata("historical_trends", len(squads)),
        "labels": labels,
        "age_evolution": series("average_age"),
        "median_age_evolution": series("median_age"),
        "league_concentration_evolution": series("top_two_league_share_pct"),
        "european_club_share_evolution": series("european_club_share_pct"),
        "experience_evolution": series("average_caps"),
        "experience_polarization_evolution": series("caps_coefficient_of_variation"),
        "market_value_evolution": series("market_value_total_eur"),
        "market_value_median_evolution": series("market_value_median_eur"),
    }


def player_overlap(df: pd.DataFrame, left_id: str, right_id: str) -> dict[str, Any]:
    """Measure player continuity between two squad snapshots."""
    left = set(df.loc[df["squad_id"] == left_id, "player_slug"])
    right = set(df.loc[df["squad_id"] == right_id, "player_slug"])
    retained = sorted(left & right)
    return {
        "left_squad_id": left_id,
        "right_squad_id": right_id,
        "retained_players": retained,
        "retained_count": len(retained),
        "right_squad_retention_share_pct": round(len(retained) / len(right) * 100, 2)
        if right
        else 0.0,
    }


def build_transition_analysis(
    df: pd.DataFrame,
    summary_payload: dict[str, Any],
) -> dict[str, Any]:
    """Build narrative transition analysis from Tite to Ancelotti."""
    current_vs_2022 = summary_payload["current_vs_2022"]["deltas"]
    current_vs_2023 = summary_payload["current_vs_2023"]["deltas"]

    insights = [
        {
            "theme": "Age Structure",
            "headline": (
                "The current squad is not structurally younger than 2022 by average age, "
                "but it carries a more visible youth tail."
            ),
            "evidence": [
                f"Average age shift vs 2022: {current_vs_2022['average_age']:+.2f} years.",
                f"Under-25 share shift vs 2022: {current_vs_2022['under_25_share_pct']:+.2f} percentage points.",
            ],
            "dashboard_use": "Frame the new-era story around distribution shape, not only the headline average.",
        },
        {
            "theme": "Experience Profile",
            "headline": "International experience became more polarized.",
            "evidence": [
                f"Average caps shift vs 2022: {current_vs_2022['average_caps']:+.2f}.",
                f"Caps coefficient-of-variation shift vs 2022: {current_vs_2022['caps_coefficient_of_variation']:+.2f}.",
            ],
            "dashboard_use": "Use mean-median gaps and CV to explain why a few veterans still anchor the squad.",
        },
        {
            "theme": "League Geography",
            "headline": "League concentration remains high, but the center of gravity changed.",
            "evidence": [
                f"Top-two league share shift vs 2022: {current_vs_2022['top_two_league_share_pct']:+.2f} percentage points.",
                f"European club share shift vs 2023: {current_vs_2023['european_club_share_pct']:+.2f} percentage points.",
            ],
            "dashboard_use": "Show top-league concentration beside Europe/Brazil share to avoid a one-league story.",
        },
        {
            "theme": "Market Value",
            "headline": "Market value remains concentrated in the upper tail.",
            "evidence": [
                f"Total market value shift vs 2022: EUR {current_vs_2022['market_value_total_eur'] / 1_000_000:+.1f}M.",
                "Median and total value should be shown together because the top tail drives the total.",
            ],
            "dashboard_use": "Use total value as scale and median value as distribution context.",
        },
    ]

    return {
        "metadata": metadata("squad_transition_analysis", len(df)),
        "transition_frame": "Tite era to Ancelotti era",
        "executive_comparative_insights": insights,
        "continuity": {
            "current_vs_2022": player_overlap(df, "bra_2022_wc", "bra_2026_ancelotti"),
            "current_vs_2023": player_overlap(df, "bra_2023_diniz", "bra_2026_ancelotti"),
        },
        "narrative_positioning": [
            "The new-era story is structural: age distribution, league geography, and experience spread.",
            "The dashboard should avoid claiming simple youth replacement; the data points to mixed renewal.",
            "Experience polarization is the clearest comparative signal.",
        ],
    }


def write_outputs(df: pd.DataFrame) -> None:
    """Write comparative CSV and JSON artifacts."""
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    DASHBOARD_DATA_DIR.mkdir(parents=True, exist_ok=True)

    comparative_master_path = PROCESSED_DATA_DIR / "comparative_player_master.csv"
    df.to_csv(comparative_master_path, index=False)
    LOGGER.info("Wrote %s", comparative_master_path)

    comparative_summary = build_comparative_summary(df)
    historical_trends = build_historical_trends(comparative_summary)
    transition_analysis = build_transition_analysis(df, comparative_summary)

    outputs = {
        "comparative_summary.json": comparative_summary,
        "historical_trends.json": historical_trends,
        "squad_transition_analysis.json": transition_analysis,
    }

    for file_name, payload in outputs.items():
        write_json(PROCESSED_DATA_DIR / file_name, payload)
        write_json(DASHBOARD_DATA_DIR / file_name, payload)


def main() -> None:
    """Run the full comparative analysis layer."""
    configure_logging()
    comparative_master = build_comparative_player_master()
    write_outputs(comparative_master)


if __name__ == "__main__":
    main()

