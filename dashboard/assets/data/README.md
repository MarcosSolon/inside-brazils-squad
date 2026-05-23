# Dashboard Data

Static JSON files in this folder are served by Vercel with the dashboard.

Generated files should come from `scripts/analysis/export_dashboard_metrics.py` after the cleaned player master table is available.

The first premium dashboard screen consumes:

- `statistical_summary.json`
- `age_distribution.json`
- `league_distribution.json`
- `executive_insights.json`
- `squad_summary.json`
- `comparative_summary.json`
- `historical_trends.json`
- `squad_transition_analysis.json`

Run `python -m scripts.analysis.run_descriptive_analysis` to refresh these files from `data/processed/player_master.csv`.

Run `python -m scripts.analysis.compare_squads` to refresh the comparative era outputs.
