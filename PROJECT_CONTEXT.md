# Project Context

## Current Architecture

Inside Brazil's Squad is a static portfolio-grade analytics storytelling project with a Python data layer and a frontend dashboard.

- `data/raw/` stores source CSV inputs, including the latest Brazil call-up and historical squad snapshots
- `data/processed/` stores cleaned analytical datasets and generated JSON outputs
- `scripts/clean/` contains preprocessing, schema validation, standardization, and player master build logic
- `scripts/analysis/` contains descriptive statistics, insight generation, comparative squad analysis, and dashboard export logic
- `dashboard/` contains the deployable frontend experience
- `dashboard/assets/data/` mirrors processed JSON files for static dashboard consumption
- `docs/` contains supporting methodology, roadmap, data dictionary, and analysis reports

The project is prepared for static deployment through `vercel.json`.

## Implemented Features

- Clean repository structure for a professional analytics portfolio
- Sample raw dataset for Brazil's latest national team call-up
- Historical support for 2022, 2023, and current squad snapshots
- Preprocessing workflow that builds `data/processed/player_master.csv`
- JSON exports for dashboard consumption
- Descriptive statistics pipeline with summaries, distributions, outlier reporting, and executive insights
- Comparative analytics layer for Tite, Diniz, and Ancelotti-era squad snapshots
- Premium dark-mode dashboard with cinematic editorial styling
- KPI overview with animated counters
- Plotly age histogram with player-rich hover labels
- Plotly league bar chart with click-based drilldown
- League selection state with one active league at a time
- Reset View interaction for clearing selected league state
- Era comparison charts using categorical year labels: 2022, 2023, 2026
- EN and PT-BR language toggle
- Foreground hero cutout using `dashboard/assets/ancelotti-cutout.png`
- Foreground conclusion cutout using `dashboard/assets/neymar-cutout.png`
- Fallback editorial texture using `dashboard/assets/hero-cinematic.svg`
- Expandable insight cards
- Final interpretation section
- Minimal premium footer with author signature, role, build note, GitHub, and LinkedIn

## Pending UX Issues

- GitHub link currently assumes the `marcossolon` handle. Confirm before public launch
- The hero and conclusion image moments now use transparent foreground cutouts instead of rectangular background photos. Keep future replacements licensed, optimized, and secondary to the analytical story
- There is no persistent top navigation after scrolling
- The dashboard does not yet include deep sections for market value, experience, trends, or outliers beyond the first product screen
- Some analytical copy is curated in JavaScript while source JSON still contains more technical language
- CDN dependencies for Tailwind and Plotly require network access in production

## Analytics Pipeline

The analytics pipeline is descriptive only. There is no machine learning.

Main flow:

1. Raw current squad data starts in `data/raw/brazil_latest_callup.csv`
2. Historical squad data lives in `data/raw/historical/`
3. Cleaning scripts validate schema, normalize categorical values, handle missing values, and derive analytical fields
4. `data/processed/player_master.csv` becomes the current squad analytical dataset
5. Comparative scripts build `data/processed/comparative_player_master.csv`
6. Analysis scripts generate descriptive outputs:
   - `statistical_summary.json`
   - `age_distribution.json`
   - `league_distribution.json`
   - `experience_analysis.json`
   - `market_value_analysis.json`
   - `outlier_report.json`
   - `executive_insights.json`
   - `comparative_summary.json`
   - `historical_trends.json`
   - `squad_transition_analysis.json`
7. Dashboard-ready files are copied into `dashboard/assets/data/`

The statistical concepts currently supported include frequency distributions, mean, median, mode, quartiles, percentiles, standard deviation, variance, range, interquartile spread, outlier detection, and distribution shape analysis.

## Dashboard Structure

Main frontend files:

- `dashboard/index.html`
- `dashboard/styles/main.css`
- `dashboard/scripts/data-loader.js`
- `dashboard/scripts/charts.js`

Dashboard sections:

- Hero section with thesis and navigation anchors
- KPI overview
- Age distribution chart
- League distribution chart with drilldown panel
- Era comparison section
- Executive insights panel
- Final interpretation section
- Minimal project footer and author signature

The visual system is premium dark mode with restrained green, gold, blue, and red accents. Subtle Ancelotti and Neymar photography layers, tactical-line overlays, stadium-light gradients, and quiet texture are used to add football atmosphere without turning the project into a fan site. The experience is intended to feel closer to a sports analytics publication than a corporate dashboard.

## Interaction Model

- Hero buttons use smooth-scroll anchors
- Age chart hover shows players within each age band, including player, age, club, and caps
- League chart click selects a single active league
- Selecting a league updates bar colors, detail cards, player chips, and league metrics
- League accent colors are controlled in `leagueAccent()`:
  - Premier League uses green
  - Serie A uses gold
  - LaLiga uses blue
  - Ligue 1 uses red
- Reset View clears the selected league and restores neutral chart state
- Insight cards expand and collapse through the evidence button
- Language toggle re-renders UI copy and dynamic narrative text
- Plotly mode bars, zoom, pan, lasso, and selection tools are disabled for an editorial reading experience

## JSON Data Flow Into The Dashboard

`dashboard/scripts/data-loader.js` defines the files required by the dashboard. It attempts to load from:

1. `dashboard/assets/data/{file}`
2. `../data/processed/{file}`

This fallback supports both static deployment and local development.

The dashboard expects:

- `statistical_summary.json` for KPI values and numeric summaries
- `age_distribution.json` for histogram bins and age summary
- `league_distribution.json` for league bars, rankings, and concentration values
- `executive_insights.json` as the analytical insight source layer
- `squad_summary.json` for player-level drilldown records
- `comparative_summary.json` for historical context
- `historical_trends.json` for era charts
- `squad_transition_analysis.json` for comparative interpretation

The visible editorial copy is now curated inside `dashboard/scripts/charts.js`, while the numbers and chart series still come from JSON.

## How To Run Locally

From the project root:

```bash
cd /Users/marcossolon/Documents/Codex/2026-05-23/i-want-to-start-a-professional/inside-brazil-squad
python3 -m http.server 8124 -d dashboard
```

Then open:

```text
http://localhost:8124
```

To regenerate data outputs:

```bash
python3 scripts/clean/run_preprocessing.py
python3 scripts/analysis/run_descriptive_analysis.py
python3 scripts/analysis/compare_squads.py
```

If script import paths fail, run from the repository root and confirm the current Python environment includes dependencies from `requirements.txt`.

## Known Bugs

- No known blocking frontend bugs after the latest browser QA pass
- Plotly and Tailwind are loaded from CDNs, so offline viewing can fail unless dependencies are bundled
- The current data still includes realistic sample enrichment values until verified field-level sources are integrated
- The dashboard does not yet persist selected language across sessions
- The current language toggle updates UI text and curated narrative, but raw JSON files remain English

## Next Recommended Improvements

- Add full experience, market value, Google Trends, and outlier sections using the existing JSON outputs
- Persist language choice in `localStorage`
- Add accessible data tables or compact chart summaries for screen readers
- Replace or retouch the current photography layers only with licensed cinematic images or self-owned editorial photography
- Bundle Tailwind and Plotly locally for production reliability
- Add a build step that copies processed JSON into `dashboard/assets/data/`
- Add unit checks for data-loader paths and dashboard JSON schemas
- Add Playwright smoke tests for chart rendering, league selection, reset behavior, and language toggling
- Replace sample enrichment fields with verified sources and document provenance in `docs/data_dictionary.md`
