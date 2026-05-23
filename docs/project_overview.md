# Project Overview

## Working Title

Inside Brazil's Squad

## Concept

This project turns Brazil's latest national team call-up into a premium analytics dashboard. The goal is to move beyond a player list and explain the squad as a statistical profile: who is young, who is experienced, where the squad is geographically concentrated, and which players sit outside the main distribution.

## Core Narrative

Brazil's latest squad is younger, globally concentrated, and statistically uneven in experience.

## Analytical Scope

The first version uses descriptive statistics only.

Included:

- Frequency distributions
- Mean
- Median
- Quartiles
- Standard deviation
- Interquartile range
- IQR-based outlier detection
- Histograms
- Distribution analysis
- Variability analysis

Excluded for now:

- Predictive modeling
- Player ranking algorithms
- Machine learning
- Expected goals modeling
- Causal inference

## Planned Dataset

The player-level table should include:

- Player
- Position
- Position group
- Age
- Club
- League
- Club country
- Caps
- Goals
- Minutes played
- Height
- Preferred foot
- Market value in EUR
- Google Trends score

## Data Source Standard

Because the project is about the latest squad, the call-up should be confirmed before analysis using a current official or highly trusted source. Record:

- Source name
- Source URL
- Publication date
- Access date
- Notes on any manual normalization

The current raw CSV is a realistic sample for pipeline development. Roster names and clubs are based on the May 18, 2026 call-up, while enrichment values should be treated as placeholders until verified field-level sources are added.

## Dashboard Storyboard

1. Establish the squad thesis in the hero.
2. Summarize roster composition and geographic concentration.
3. Show whether age is centered around youth or experience.
4. Compare caps and goals to reveal uneven senior-team exposure.
5. Analyze market value spread and concentration.
6. Compare squad eras across age, league concentration, experience, and market value.
7. Compare public attention using Google Trends.
8. Identify outliers with transparent statistical rules.
9. Close with executive insights recruiters can read quickly.

## Audience

The intended audience is data recruiters, analytics managers, football analysts, and LinkedIn viewers who need to understand the author's analytical judgment quickly.
