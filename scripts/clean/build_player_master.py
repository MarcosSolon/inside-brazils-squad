"""Build the analysis-ready player master dataset.

The pipeline keeps raw source data auditable while producing a stable table for
descriptive statistics, distribution analysis, and dashboard exports. Numeric
missing values are not blindly imputed because means, medians, quartiles, and
outlier rules should only use observed values unless a later methodology chooses
an explicit imputation strategy.
"""

from __future__ import annotations

import argparse
import json
import logging
from typing import Any

import numpy as np
import pandas as pd

from scripts.clean.schema import (
    CATEGORICAL_COLUMNS,
    NUMERIC_COLUMNS,
    NUMERIC_RANGES,
    RAW_REQUIRED_COLUMNS,
)
from scripts.clean.standardize import (
    clean_text_series,
    make_player_slug,
    standardize_position_group,
    standardize_preferred_foot,
)
from scripts.utils.paths import PROCESSED_DATA_DIR, RAW_DATA_DIR

LOGGER = logging.getLogger(__name__)


def configure_logging() -> None:
    """Configure basic logging for local pipeline runs."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def read_raw_callup(raw_file=RAW_DATA_DIR / "brazil_latest_callup.csv") -> pd.DataFrame:
    """Read the raw CSV as strings so validation controls type coercion."""
    LOGGER.info("Reading raw call-up file: %s", raw_file)
    return pd.read_csv(raw_file, dtype="string", keep_default_na=True)


def validate_required_columns(df: pd.DataFrame) -> None:
    """Fail fast when the raw file does not match the expected contract."""
    missing_columns = sorted(set(RAW_REQUIRED_COLUMNS) - set(df.columns))

    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    LOGGER.info("Raw schema validated with %s required columns.", len(RAW_REQUIRED_COLUMNS))


def coerce_numeric_columns(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Convert numeric fields and report missing, invalid, and range issues."""
    cleaned = df.copy()
    report: dict[str, Any] = {}

    for column in NUMERIC_COLUMNS:
        raw = cleaned[column].astype("string").str.strip()
        missing_mask = raw.isna() | raw.eq("")
        coerced = pd.to_numeric(raw, errors="coerce")
        invalid_mask = ~missing_mask & coerced.isna()

        lower, upper = NUMERIC_RANGES[column]
        range_mask = pd.Series(False, index=cleaned.index)

        if lower is not None:
            range_mask = range_mask | (coerced < lower)
        if upper is not None:
            range_mask = range_mask | (coerced > upper)

        cleaned[column] = coerced
        cleaned[f"{column}_missing"] = missing_mask

        report[column] = {
            "missing_count": int(missing_mask.sum()),
            "invalid_count": int(invalid_mask.sum()),
            "range_issue_count": int(range_mask.fillna(False).sum()),
        }

        if invalid_mask.any():
            LOGGER.warning("Column %s has %s invalid numeric values.", column, invalid_mask.sum())

        if range_mask.any():
            LOGGER.warning("Column %s has %s values outside expected range.", column, range_mask.sum())

    return cleaned, report


def standardize_categorical_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize categorical values for stable frequency distributions."""
    cleaned = df.copy()

    for column in CATEGORICAL_COLUMNS:
        cleaned[column] = clean_text_series(cleaned[column])

    cleaned["preferred_foot"] = cleaned["preferred_foot"].map(standardize_preferred_foot)
    cleaned["position_group"] = cleaned["position"].map(standardize_position_group)
    cleaned["player_slug"] = cleaned["player"].map(make_player_slug)
    cleaned["club_country"] = cleaned["country"]
    cleaned["league_country"] = cleaned["league"] + " (" + cleaned["country"] + ")"

    return cleaned


def add_analytical_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add descriptive-analysis features without changing raw metric meaning."""
    cleaned = df.copy()
    cleaned = cleaned.rename(columns={"height": "height_cm"})
    cleaned["market_value_eur_millions"] = cleaned["market_value_eur"] / 1_000_000
    cleaned["goals_per_cap"] = np.where(
        cleaned["caps"].fillna(0) > 0,
        cleaned["goals"] / cleaned["caps"],
        np.nan,
    )
    cleaned["minutes_per_cap"] = np.where(
        cleaned["caps"].fillna(0) > 0,
        cleaned["minutes_played"] / cleaned["caps"],
        np.nan,
    )
    cleaned["is_domestic_club"] = cleaned["country"].eq("Brazil")

    cleaned["age_band"] = pd.cut(
        cleaned["age"],
        bins=[0, 21, 24, 28, 32, 99],
        labels=["U21", "22-24", "25-28", "29-32", "33+"],
        right=True,
    ).astype("string")
    cleaned["age_band"] = cleaned["age_band"].fillna("Unknown")

    cleaned["experience_tier"] = pd.cut(
        cleaned["caps"],
        bins=[-1, 5, 20, 50, 100, np.inf],
        labels=["Newcomer", "Emerging", "Established", "Veteran", "Icon"],
        right=True,
    ).astype("string")
    cleaned["experience_tier"] = cleaned["experience_tier"].fillna("Unknown")

    return cleaned


def build_data_quality_report(
    raw_df: pd.DataFrame,
    processed_df: pd.DataFrame,
    numeric_report: dict[str, Any],
) -> dict[str, Any]:
    """Create a compact report that explains pipeline health."""
    duplicate_players = (
        processed_df.loc[processed_df["player"].duplicated(keep=False), "player"]
        .dropna()
        .sort_values()
        .tolist()
    )

    return {
        "row_count": int(len(processed_df)),
        "column_count_raw": int(raw_df.shape[1]),
        "column_count_processed": int(processed_df.shape[1]),
        "required_columns": RAW_REQUIRED_COLUMNS,
        "numeric_validation": numeric_report,
        "duplicate_players": duplicate_players,
        "categorical_levels": {
            "position_group": sorted(processed_df["position_group"].dropna().unique().tolist()),
            "country": sorted(processed_df["country"].dropna().unique().tolist()),
            "league": sorted(processed_df["league"].dropna().unique().tolist()),
            "preferred_foot": sorted(processed_df["preferred_foot"].dropna().unique().tolist()),
        },
        "real_data_note": (
            "Roster names and clubs are based on the May 18, 2026 call-up sample. "
            "Enrichment fields should be replaced with verified production sources "
            "before publishing final analysis."
        ),
    }


def build_player_master(
    raw_file=RAW_DATA_DIR / "brazil_latest_callup.csv",
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Load raw data and return a cleaned player-level dataset plus QA report."""
    raw_df = read_raw_callup(raw_file)
    validate_required_columns(raw_df)

    working = raw_df[RAW_REQUIRED_COLUMNS].copy()
    working, numeric_report = coerce_numeric_columns(working)
    working = standardize_categorical_columns(working)
    processed = add_analytical_features(working)

    report = build_data_quality_report(raw_df, processed, numeric_report)
    LOGGER.info("Built processed player master with %s rows.", len(processed))

    return processed, report


def write_outputs(player_master: pd.DataFrame, report: dict[str, Any]) -> None:
    """Write processed CSV and quality report artifacts."""
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)

    player_master_path = PROCESSED_DATA_DIR / "player_master.csv"
    report_path = PROCESSED_DATA_DIR / "data_quality_report.json"

    player_master.to_csv(player_master_path, index=False)
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    LOGGER.info("Wrote %s", player_master_path)
    LOGGER.info("Wrote %s", report_path)


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for local pipeline runs."""
    parser = argparse.ArgumentParser(description="Build the processed Brazil squad dataset.")
    parser.add_argument(
        "--raw-file",
        default=RAW_DATA_DIR / "brazil_latest_callup.csv",
        type=str,
        help="Path to the raw call-up CSV.",
    )
    return parser.parse_args()


def main() -> None:
    """Write the cleaned player master table and data quality report."""
    configure_logging()
    args = parse_args()
    player_master, report = build_player_master(args.raw_file)
    write_outputs(player_master, report)


if __name__ == "__main__":
    main()
