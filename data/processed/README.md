# Processed Data

Store cleaned, analysis-ready datasets exported by the scripts in `scripts/clean/` and `scripts/analysis/`.

Generated outputs:

- `player_master.csv`
- `squad_summary.json`
- `data_quality_report.json`
- `statistical_summary.json`
- `league_distribution.json`
- `age_distribution.json`
- `experience_analysis.json`
- `market_value_analysis.json`
- `outlier_report.json`
- `executive_insights.json`
- `comparative_player_master.csv`
- `comparative_summary.json`
- `historical_trends.json`
- `squad_transition_analysis.json`

Run the local preprocessing workflow from the repository root:

```bash
python -m scripts.clean.run_preprocessing
```

`player_master.csv` is the primary analysis table. `squad_summary.json` is mirrored into `dashboard/assets/data/` for static dashboard consumption.

Run the descriptive analysis layer:

```bash
python -m scripts.analysis.run_descriptive_analysis
```

The analysis outputs are JSON-first so future dashboard sections can consume structured summaries, frequency distributions, outlier records, and executive insight cards without recalculating statistics in the browser.

Run the comparative era analysis layer:

```bash
python -m scripts.analysis.compare_squads
```
