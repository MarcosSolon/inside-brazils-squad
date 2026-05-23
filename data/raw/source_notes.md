# Raw Source Notes

## Current Sample File

`data/raw/brazil_latest_callup.csv` is a realistic sample file for the first data-layer build.

The roster names and clubs are based on the May 18, 2026 Brazil call-up reported by CBF, GE, and FIFA:

- CBF: https://www.cbf.com.br/selecao-brasileira/noticias/selecao-masculina/a/carlo-ancelotti-convoca-os-26-jogadores-que-vao-tentar-o-hexa-na-copa-do-mundo
- GE: https://ge.globo.com/google/amp/futebol/copa-do-mundo/noticia/2026/05/18/convocados-da-selecao-brasileira-para-a-copa-do-mundo-2026-veja-a-lista-de-ancelotti.ghtml
- FIFA: https://www.fifa.com/pt/articles/brasil-jogadores-convocados-copa-do-mundo-2026

The enrichment fields in this sample file are placeholders for analytics engineering work:

- `market_value_eur`
- `caps`
- `goals`
- `minutes_played`
- `height`
- `preferred_foot`
- `google_trends_score`

Before publishing final analysis, replace placeholder enrichment values with verified source extracts and record the source, access date, and transformation notes here.

## Real-Data Integration Rules

1. Keep the raw file schema stable.
2. Do not overwrite a sourced raw file without documenting why.
3. Preserve missing values in raw data instead of inventing zeros.
4. Add source notes for each field family: roster, club metadata, market value, international experience, minutes, physical profile, and Google Trends.
5. Run `python -m scripts.clean.run_preprocessing` after updating raw data.
