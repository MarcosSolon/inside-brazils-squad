# Inside Brazil's Squad

Premium football intelligence editorial about Brazil's latest national team call-up.

This project combines Python analytics, descriptive statistics, dashboard engineering, and editorial data storytelling. It is designed as a portfolio-grade interactive experience for sports analytics, data storytelling, and frontend analytics roles.

## Core Thesis

Brazil's transition is more structural than generational.

The story is not only whether the squad is young. It is where the players come from, how experience is distributed, which leagues shape the roster, and where market value gathers.

## What Is Included

- Interactive bilingual dashboard in English and PT-BR
- Premium dark editorial interface with football foreground cutouts
- Descriptive statistics pipeline using pandas and numpy
- Historical comparison across Brazil 2022, 2023, and current squad snapshots
- Plotly charts with storytelling-oriented interactions
- Dashboard-ready JSON exports
- Data dictionary, project context, and analytical reports
- Vercel-ready static deployment configuration

## Tech Stack

- Python
- pandas
- numpy
- Plotly
- HTML
- TailwindCSS
- Vanilla JavaScript
- Vercel

## Repository Structure

```text
inside-brazil-squad/
|-- dashboard/
|   |-- assets/
|   |-- components/
|   |-- scripts/
|   |-- styles/
|   `-- index.html
|-- data/
|   |-- external/
|   |-- processed/
|   `-- raw/
|-- docs/
|-- notebooks/
|-- scripts/
|   |-- analysis/
|   |-- clean/
|   |-- collect/
|   `-- utils/
|-- PROJECT_CONTEXT.md
|-- README.md
|-- requirements.txt
`-- vercel.json
```

## Analytics Pipeline

The project starts from a sample raw call-up file and produces analysis-ready datasets plus JSON files consumed by the dashboard.

```text
data/raw/brazil_latest_callup.csv
        |
        v
scripts/clean/run_preprocessing.py
        |
        v
data/processed/player_master.csv
        |
        v
scripts/analysis/run_descriptive_analysis.py
        |
        v
data/processed/*.json
        |
        v
dashboard/assets/data/*.json
        |
        v
dashboard/index.html
```

Comparative era analysis is generated through:

```bash
python -m scripts.analysis.compare_squads
```

## Analytical Outputs

- `statistical_summary.json`
- `league_distribution.json`
- `age_distribution.json`
- `experience_analysis.json`
- `market_value_analysis.json`
- `outlier_report.json`
- `executive_insights.json`
- `comparative_summary.json`
- `historical_trends.json`
- `squad_transition_analysis.json`

## Run Locally

Create the Python environment:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Regenerate the data layer:

```bash
python -m scripts.clean.run_preprocessing
python -m scripts.analysis.run_descriptive_analysis
python -m scripts.analysis.compare_squads
```

Serve the dashboard:

```bash
python -m http.server 8000 -d dashboard
```

Open:

```text
http://localhost:8000
```

## Deployment

The repository is configured for Vercel as a static dashboard.

- Output directory: `dashboard`
- Build command: none
- Entry point: `dashboard/index.html`

## Data Status

The current dataset is a realistic sample layer created for portfolio development. It supports descriptive statistics, comparative storytelling, and dashboard interactions. Before using the project as a factual public analysis, replace sample enrichment fields with verified external sources and rerun the pipeline.

No machine learning is included in this release.

## Author

Marcos Solon

Data Analytics and Sports Storytelling

[LinkedIn](https://www.linkedin.com/in/marcos-solon-b6027a266/?locale=pt) | [GitHub](https://github.com/MarcosSolon)
