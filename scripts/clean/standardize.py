"""Reusable standardization helpers for raw football roster data."""

from __future__ import annotations

import re

import pandas as pd

from scripts.clean.schema import POSITION_GROUP_MAP, PREFERRED_FOOT_MAP


def normalize_whitespace(value: object) -> object:
    """Trim repeated whitespace while preserving missing values."""
    if pd.isna(value):
        return pd.NA

    normalized = re.sub(r"\s+", " ", str(value)).strip()
    return normalized if normalized else pd.NA


def normalize_key(value: object) -> str:
    """Create a lowercase lookup key for categorical standardization."""
    if pd.isna(value):
        return "unknown"

    return re.sub(r"\s+", " ", str(value)).strip().lower()


def clean_text_series(series: pd.Series, fallback: str = "Unknown") -> pd.Series:
    """Return a string series with clean whitespace and a categorical fallback."""
    cleaned = series.map(normalize_whitespace).astype("string")
    return cleaned.fillna(fallback)


def standardize_position_group(position: object) -> str:
    """Map detailed position labels into analytical position groups."""
    return POSITION_GROUP_MAP.get(normalize_key(position), "Unknown")


def standardize_preferred_foot(value: object) -> str:
    """Normalize footedness labels for frequency analysis."""
    return PREFERRED_FOOT_MAP.get(normalize_key(value), "Unknown")


def make_player_slug(player: object) -> str:
    """Create a stable dashboard key from the player name."""
    if pd.isna(player):
        return "unknown-player"

    slug = normalize_key(player)
    slug = re.sub(r"[^a-z0-9]+", "-", slug).strip("-")
    return slug or "unknown-player"

