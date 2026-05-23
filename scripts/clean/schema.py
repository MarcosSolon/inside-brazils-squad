"""Column contracts and value maps for the call-up preprocessing layer."""

from __future__ import annotations

RAW_REQUIRED_COLUMNS = [
    "player",
    "position",
    "age",
    "club",
    "league",
    "country",
    "market_value_eur",
    "caps",
    "goals",
    "minutes_played",
    "height",
    "preferred_foot",
    "google_trends_score",
]

NUMERIC_COLUMNS = [
    "age",
    "market_value_eur",
    "caps",
    "goals",
    "minutes_played",
    "height",
    "google_trends_score",
]

CATEGORICAL_COLUMNS = [
    "player",
    "position",
    "club",
    "league",
    "country",
    "preferred_foot",
]

NUMERIC_RANGES = {
    "age": (15, 45),
    "market_value_eur": (0, None),
    "caps": (0, None),
    "goals": (0, None),
    "minutes_played": (0, None),
    "height": (150, 220),
    "google_trends_score": (0, 100),
}

POSITION_GROUP_MAP = {
    "goalkeeper": "Goalkeeper",
    "left back": "Defender",
    "right back": "Defender",
    "centre back": "Defender",
    "center back": "Defender",
    "defender": "Defender",
    "defensive midfielder": "Midfielder",
    "central midfielder": "Midfielder",
    "attacking midfielder": "Midfielder",
    "midfielder": "Midfielder",
    "left winger": "Forward",
    "right winger": "Forward",
    "winger": "Forward",
    "striker": "Forward",
    "forward": "Forward",
}

PREFERRED_FOOT_MAP = {
    "right": "Right",
    "left": "Left",
    "both": "Both",
    "two-footed": "Both",
    "unknown": "Unknown",
}

ANALYSIS_NUMERIC_COLUMNS = [
    "age",
    "market_value_eur",
    "caps",
    "goals",
    "minutes_played",
    "height_cm",
    "google_trends_score",
]

FREQUENCY_COLUMNS = [
    "position_group",
    "position",
    "club",
    "league",
    "country",
    "preferred_foot",
    "age_band",
    "experience_tier",
]
