"""Export dashboard-ready JSON files from the cleaned player master dataset."""

from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from typing import Any

import pandas as pd

from scripts.analysis.descriptive_stats import (
    frequency_distribution,
    iqr_outlier_mask,
    summarize_distribution,
)
from scripts.clean.schema import ANALYSIS_NUMERIC_COLUMNS, FREQUENCY_COLUMNS
from scripts.utils.paths import DASHBOARD_DATA_DIR, PROCESSED_DATA_DIR

LOGGER = logging.getLogger(__name__)


def _json_safe_records(df: pd.DataFrame) -> list[dict[str, Any]]:
    """Convert a DataFrame to JSON-safe records with nulls instead of NaN."""
    return df.astype(object).where(pd.notna(df), None).to_dict(orient="records")


def _metric_value(df: pd.DataFrame, column: str, formatter: str = "{:.1f}") -> str:
    """Format a median metric while tolerating missing source values."""
    value = pd.to_numeric(df[column], errors="coerce").median()
    if pd.isna(value):
        return "N/A"
    return formatter.format(value)


def _distribution_payload(df: pd.DataFrame, column: str) -> dict[str, Any]:
    """Return summary stats and raw values for one analytical distribution."""
    values = pd.to_numeric(df[column], errors="coerce").dropna()
    return {
        "summary": summarize_distribution(values),
        "values": values.round(4).tolist(),
    }


def _outlier_records(df: pd.DataFrame, column: str) -> list[dict[str, Any]]:
    """Return player-level IQR outliers for a metric."""
    mask = iqr_outlier_mask(df[column])
    fields = ["player", "position_group", "club", "country", column]
    return _json_safe_records(df.loc[mask, fields].sort_values(column, ascending=False))


def build_dashboard_payload(df: pd.DataFrame) -> dict[str, Any]:
    """Build a static JSON payload for dashboard consumption."""
    distributions = {
        column: _distribution_payload(df, column)
        for column in ANALYSIS_NUMERIC_COLUMNS
        if column in df.columns
    }
    frequency = {
        column: _json_safe_records(frequency_distribution(df, column))
        for column in FREQUENCY_COLUMNS
        if column in df.columns
    }
    outliers = {
        column: _outlier_records(df, column)
        for column in ANALYSIS_NUMERIC_COLUMNS
        if column in df.columns
    }

    cap_stats = summarize_distribution(df["caps"])
    summary = {
        "metadata": {
            "dataset": "brazil_latest_callup",
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "row_count": int(len(df)),
            "source_note": (
                "Sample analytical dataset. Replace placeholder enrichment values "
                "with verified real-data sources before publishing final analysis."
            ),
        },
        "metrics": [
            {"label": "Players", "value": str(len(df)), "note": "Total players in the call-up."},
            {
                "label": "Median Age",
                "value": _metric_value(df, "age"),
                "note": "Center point of the age distribution.",
            },
            {
                "label": "Club Countries",
                "value": str(df["country"].nunique()),
                "note": "Distinct countries represented by player clubs.",
            },
            {
                "label": "Caps IQR",
                "value": f"{cap_stats['iqr']:.1f}",
                "note": "Middle-half spread in senior Brazil appearances.",
            },
        ],
        "distributions": distributions,
        "frequency": frequency,
        "outliers": outliers,
        "age": distributions["age"]["summary"],
        "age_values": distributions["age"]["values"],
        "caps": distributions["caps"]["summary"],
        "cap_values": distributions["caps"]["values"],
        "market_value_eur": distributions["market_value_eur"]["summary"],
        "market_value_values_eur_millions": (
            pd.to_numeric(df["market_value_eur"], errors="coerce").dropna().div(1_000_000).round(2).tolist()
        ),
        "trends": df[["player", "google_trends_score"]]
        .rename(columns={"google_trends_score": "index"})
        .dropna()
        .pipe(_json_safe_records),
        "club_country_distribution": frequency.get("country", []),
        "position_distribution": frequency.get("position_group", []),
        "players": _json_safe_records(
            df[
                [
                    "player",
                    "position",
                    "position_group",
                    "age",
                    "club",
                    "league",
                    "country",
                    "market_value_eur",
                    "caps",
                    "goals",
                    "minutes_played",
                    "height_cm",
                    "preferred_foot",
                    "google_trends_score",
                ]
            ]
        ),
    }

    return summary


def export_dashboard_metrics(df: pd.DataFrame | None = None) -> dict[str, Any]:
    """Create JSON extracts consumed by the static dashboard."""
    if df is None:
        player_master_path = PROCESSED_DATA_DIR / "player_master.csv"
        LOGGER.info("Reading processed player master: %s", player_master_path)
        df = pd.read_csv(player_master_path)

    summary = build_dashboard_payload(df)
    output_path = PROCESSED_DATA_DIR / "squad_summary.json"
    DASHBOARD_DATA_DIR.mkdir(parents=True, exist_ok=True)
    dashboard_output_path = DASHBOARD_DATA_DIR / "squad_summary.json"

    output_path.write_text(json.dumps(summary, indent=2, allow_nan=False), encoding="utf-8")
    dashboard_output_path.write_text(
        json.dumps(summary, indent=2, allow_nan=False), encoding="utf-8"
    )

    LOGGER.info("Wrote %s", output_path)
    LOGGER.info("Wrote %s", dashboard_output_path)
    return summary


def main() -> None:
    """Create JSON extracts consumed by the static dashboard."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
    export_dashboard_metrics()


if __name__ == "__main__":
    main()
