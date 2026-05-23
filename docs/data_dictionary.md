# Data Dictionary

This document defines the raw and processed data contracts for the first analytics layer of **Inside Brazil's Squad**.

## Raw Dataset

Path: `data/raw/brazil_latest_callup.csv`

The raw file should preserve source values with minimal editing. Missing numeric values should stay blank in the CSV so the preprocessing layer can validate and report them.

| Column | Type | Required | Description |
| --- | --- | --- | --- |
| `player` | string | yes | Player name from the call-up source. |
| `position` | string | yes | Detailed position label, such as Goalkeeper, Centre Back, or Left Winger. |
| `age` | number | yes | Player age at the call-up reference date. |
| `club` | string | yes | Player club at the call-up reference date. |
| `league` | string | yes | Club league at the call-up reference date. |
| `country` | string | yes | Country where the player's club competes. |
| `market_value_eur` | number | yes | Market value estimate in EUR. Blank if not sourced. |
| `caps` | number | yes | Senior Brazil appearances at the reference date. |
| `goals` | number | yes | Senior Brazil goals at the reference date. |
| `minutes_played` | number | yes | Senior Brazil minutes played at the reference date. |
| `height` | number | yes | Player height in centimeters. |
| `preferred_foot` | string | yes | Preferred foot: Left, Right, Both, or Unknown. |
| `google_trends_score` | number | yes | Normalized Google Trends score from 0 to 100. Blank if not sourced. |

## Processed Dataset

Path: `data/processed/player_master.csv`

The processed file is analysis-ready. It standardizes categories, preserves numeric missingness, and adds derived fields for descriptive statistics.

| Column | Type | Description |
| --- | --- | --- |
| `player` | string | Cleaned player name. |
| `position` | string | Cleaned detailed position label. |
| `age` | number | Numeric age. |
| `club` | string | Cleaned club name. |
| `league` | string | Cleaned league name. |
| `country` | string | Cleaned club country. |
| `market_value_eur` | number | Numeric market value in EUR. Missing values remain missing. |
| `caps` | number | Numeric senior Brazil appearances. |
| `goals` | number | Numeric senior Brazil goals. |
| `minutes_played` | number | Numeric senior Brazil minutes. |
| `height_cm` | number | Numeric height in centimeters. |
| `preferred_foot` | string | Standardized footedness. |
| `google_trends_score` | number | Numeric normalized search interest score. |
| `*_missing` | boolean | Missingness flags for each raw numeric field. |
| `position_group` | string | Analytical group: Goalkeeper, Defender, Midfielder, Forward, or Unknown. |
| `player_slug` | string | Stable key for dashboard use. |
| `club_country` | string | Alias retained for dashboard compatibility. |
| `league_country` | string | League and country combined to avoid conflating leagues with the same name. |
| `market_value_eur_millions` | number | Market value converted to EUR millions. |
| `goals_per_cap` | number | Goals divided by caps when caps are greater than zero. |
| `minutes_per_cap` | number | Minutes divided by caps when caps are greater than zero. |
| `is_domestic_club` | boolean | Whether the player is attached to a Brazilian club. |
| `age_band` | string | Age group used for frequency analysis. |
| `experience_tier` | string | Caps-based tier: Newcomer, Emerging, Established, Veteran, Icon, or Unknown. |

## Dashboard JSON

Paths:

- `data/processed/squad_summary.json`
- `dashboard/assets/data/squad_summary.json`

The JSON payload includes:

- `metadata`
- `metrics`
- `distributions`
- `frequency`
- `outliers`
- compatibility fields for the current dashboard scaffold
- compact player records

## Descriptive Analysis Outputs

Paths:

- `data/processed/statistical_summary.json`
- `data/processed/league_distribution.json`
- `data/processed/age_distribution.json`
- `data/processed/experience_analysis.json`
- `data/processed/market_value_analysis.json`
- `data/processed/outlier_report.json`
- `data/processed/executive_insights.json`

These files are produced by `python -m scripts.analysis.run_descriptive_analysis` and provide dashboard-ready analytical intelligence, including summary statistics, distribution bins, frequency tables, IQR outlier records, and natural-language insight structures.

## Statistical Readiness

The processed dataset supports:

- Frequency distributions from categorical columns
- Mean and median from numeric columns
- Quartiles and interquartile range
- Standard deviation
- IQR-based outlier detection
- Histogram-ready numeric arrays
- Distribution and variability analysis

## Missing-Value Policy

Categorical missing values are standardized to `Unknown`.

Numeric missing values are preserved as missing and tracked with explicit `*_missing` flags. This avoids distorting descriptive statistics with artificial zeroes.

## Current Sample Caveat

The current raw file is a realistic sample for building the data layer. Roster names and clubs are based on the May 18, 2026 Brazil call-up. Enrichment fields such as market values, caps, minutes, heights, and Google Trends scores should be replaced with verified source extracts before public analytical claims are made.
