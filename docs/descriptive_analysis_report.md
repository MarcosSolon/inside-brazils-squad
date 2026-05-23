# Descriptive Analysis Report

## Executive View

This report summarizes the current sample analytical dataset for Inside Brazil's Squad. It uses descriptive statistics only: no prediction, no player scoring model, and no machine learning.

- The squad is not uniformly young; its median age sits closer to prime years.
- Experience is uneven and pulled upward by senior outliers.
- League representation is concentrated, with the Premier League and Brazil's Serie A forming the largest blocs.
- Market value is right-skewed, so median and top-player concentration are more informative than the mean alone.

## Age Profile

The squad's median age is 28.5, with an interquartile range from 25.0 to 32.0. This indicates that the squad has visible young players but is not centered entirely around youth.

## Experience Profile

Experience is uneven: mean caps are 30.9, while median caps are 17.0. The coefficient of variation is 1.04, which supports the interpretation that senior international exposure is concentrated among a smaller veteran group.

## League Concentration

Premier League (England) is the largest league source with 8 players, representing 30.8% of the squad. The dashboard story should compare this concentration with the broader international spread.

## Market Value

Market value is right-skewed: the mean is EUR 38.0M, while the median is EUR 25.0M. The top three players account for 33.2% of observed squad value, which makes concentration a more useful frame than average value alone.

## Outliers

The IQR method flagged 16 metric-level outlier records. These should be annotated as statistical exceptions in future dashboard storytelling rather than hidden from the analysis.

## Methodological Note

The current dataset includes realistic sample enrichment values. Before publication, replace placeholder fields with verified sources and regenerate all outputs with `python -m scripts.analysis.run_descriptive_analysis`.
