# Roadmap

## Phase 0: Repository Setup

- [x] Create scalable project structure
- [x] Add Python requirements
- [x] Add dashboard scaffold
- [x] Add Vercel deployment config
- [x] Add project documentation
- [x] Initialize Git

## Phase 1: Data Collection

- [x] Confirm Brazil's latest national team call-up context
- [x] Create sample `data/raw/brazil_latest_callup.csv`
- [x] Document source metadata and sample caveats
- [ ] Add external league and country metadata
- [ ] Add Google Trends export workflow
- [ ] Replace sample enrichment values with verified field-level sources

## Phase 2: Data Cleaning

- [x] Validate required schema
- [x] Normalize player names and position groups
- [x] Convert ages, caps, goals, market values, minutes, heights, and trends scores
- [x] Export `data/processed/player_master.csv`
- [x] Add basic data quality checks

## Phase 3: Descriptive Analysis

- [x] Generate frequency distributions
- [x] Calculate mean, median, quartiles, IQR, and standard deviation
- [x] Detect outliers using IQR fences
- [x] Write analysis notes for each dashboard section
- [x] Export dashboard-ready JSON files
- [x] Generate descriptive analysis markdown report

## Phase 4: Dashboard Build

- [ ] Replace scaffold sample values with processed JSON
- [ ] Add reusable chart components
- [ ] Add responsive refinements
- [ ] Add source notes and methodology drawer
- [ ] Optimize for LinkedIn portfolio screenshots

## Phase 5: Deployment

- [ ] Connect GitHub repository to Vercel
- [ ] Configure production deployment
- [ ] Add final README screenshots
- [ ] Publish LinkedIn project post

## Phase 6: Historical Comparison

- [x] Add 2022 World Cup and 2023 transition squad snapshots
- [x] Generate comparative summary JSON
- [x] Generate historical trends JSON
- [x] Generate squad transition analysis JSON
- [x] Add comparative dashboard charts
- [ ] Replace sample enrichment fields with verified historical field-level sources
