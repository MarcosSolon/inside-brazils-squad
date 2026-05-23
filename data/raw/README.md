# Raw Data

Store source files exactly as collected.

Expected first file:

- `brazil_latest_callup.csv`

Do not overwrite raw source files after analysis begins. If the squad is updated, add a new dated raw file and document the source in `docs/project_overview.md`.

Expected raw schema:

- `player`
- `position`
- `age`
- `club`
- `league`
- `country`
- `market_value_eur`
- `caps`
- `goals`
- `minutes_played`
- `height`
- `preferred_foot`
- `google_trends_score`

The current CSV is a realistic sample that lets the preprocessing pipeline run end to end. See `source_notes.md` before treating enrichment values as publishable facts.
