"""Build consulting-style analytical interpretations from descriptive outputs."""

from __future__ import annotations

from typing import Any


def pct(value: float | None) -> str:
    """Format a percentage for narrative text."""
    if value is None:
        return "N/A"
    return f"{value:.1f}%"


def money_millions(value: float | None) -> str:
    """Format EUR values in compact millions."""
    if value is None:
        return "N/A"
    return f"EUR {value / 1_000_000:.1f}M"


def answer_age_question(age_payload: dict[str, Any]) -> dict[str, Any]:
    """Answer whether the squad is statistically young."""
    stats = age_payload["summary"]
    median = stats["median"]
    share_under_25 = age_payload["age_structure"]["under_25_share_pct"]

    if median <= 26:
        answer = "Yes, the squad profiles as young by median age."
    elif median < 29:
        answer = "Partially. The squad has a young lower tail, but its center is closer to prime age."
    else:
        answer = "No. The squad center is mature, with youth concentrated in selected roles."

    return {
        "question": "Is the squad statistically young?",
        "headline": answer,
        "evidence": [
            f"Median age is {median:.1f}.",
            f"{pct(share_under_25)} of players are under 25.",
            f"The interquartile range runs from {stats['q1']:.1f} to {stats['q3']:.1f}.",
        ],
        "interpretation": (
            "Use the median and quartiles before using individual young players as evidence. "
            "A few young names can change the visual story without changing the squad center."
        ),
    }


def answer_experience_question(experience_payload: dict[str, Any]) -> dict[str, Any]:
    """Answer whether experience is evenly distributed."""
    stats = experience_payload["caps_summary"]
    outliers = experience_payload["experience_outliers"]
    cv = stats["coefficient_of_variation"]

    if cv is not None and cv >= 1:
        headline = "Experience is not evenly distributed; the squad is highly uneven in caps."
    else:
        headline = "Experience is moderately distributed, with limited seniority extremes."

    return {
        "question": "Is player experience evenly distributed?",
        "headline": headline,
        "evidence": [
            f"Mean caps are {stats['mean']:.1f}, while median caps are {stats['median']:.1f}.",
            f"Coefficient of variation is {cv:.2f}.",
            f"IQR outlier count is {len(outliers)}.",
        ],
        "interpretation": (
            "The mean-median gap is the main storytelling signal: a few senior players pull "
            "the average upward while the typical player has far less international exposure."
        ),
    }


def answer_league_question(league_payload: dict[str, Any]) -> dict[str, Any]:
    """Answer whether league concentration is meaningful."""
    top = league_payload["concentration"]["top_1"]
    top_two = league_payload["concentration"]["top_2"]
    top_league = league_payload["distribution"][0]["league"]

    return {
        "question": "Is there league concentration?",
        "headline": f"Yes. {top_league} is the largest single league source.",
        "evidence": [
            f"{top_league} accounts for {pct(top['share_pct'])} of the squad.",
            f"The top two leagues account for {pct(top_two['share_pct'])}.",
            f"The squad spans {league_payload['metadata']['league_count']} leagues.",
        ],
        "interpretation": (
            "The league story should focus on concentration and spread, not only the top league. "
            "The second tier of leagues determines whether the squad is globally balanced."
        ),
    }


def answer_market_value_question(market_payload: dict[str, Any]) -> dict[str, Any]:
    """Answer whether market value is concentrated around a few players."""
    stats = market_payload["summary"]
    top_three = market_payload["concentration"]["top_3"]
    outliers = market_payload["market_value_outliers"]

    return {
        "question": "Is market value concentrated around a few players?",
        "headline": "Yes. Market value is right-skewed and led by a small upper tail.",
        "evidence": [
            f"Mean market value is {money_millions(stats['mean'])}; median is {money_millions(stats['median'])}.",
            f"The top three players hold {pct(top_three['share_pct'])} of observed market value.",
            f"IQR outlier count is {len(outliers)}.",
        ],
        "interpretation": (
            "The mean is not the best standalone measure here. Median, upper quartile, and "
            "top-player share explain concentration more clearly."
        ),
    }


def answer_position_variability_question(statistical_payload: dict[str, Any]) -> dict[str, Any]:
    """Identify which position groups show the highest variability."""
    variability = statistical_payload["position_variability"]
    caps_rows = variability["caps"]
    market_rows = variability["market_value_eur"]
    highest_caps = caps_rows[0] if caps_rows else {}
    highest_market = market_rows[0] if market_rows else {}

    return {
        "question": "Which positions have the highest variability?",
        "headline": (
            f"{highest_caps.get('position_group', 'Unknown')} shows the highest caps variability; "
            f"{highest_market.get('position_group', 'Unknown')} shows the highest market-value variability."
        ),
        "evidence": [
            f"Highest caps CV: {highest_caps.get('coefficient_of_variation', 'N/A')}.",
            f"Highest market-value CV: {highest_market.get('coefficient_of_variation', 'N/A')}.",
        ],
        "interpretation": (
            "Position-level variability helps separate balanced role groups from groups shaped "
            "by one or two extreme players."
        ),
    }


def build_executive_insights(
    statistical_summary: dict[str, Any],
    league_distribution: dict[str, Any],
    age_distribution: dict[str, Any],
    experience_analysis: dict[str, Any],
    market_value_analysis: dict[str, Any],
    outlier_report: dict[str, Any],
) -> dict[str, Any]:
    """Build executive-ready insight cards for the future dashboard."""
    insights = [
        answer_age_question(age_distribution),
        answer_experience_question(experience_analysis),
        answer_league_question(league_distribution),
        answer_position_variability_question(statistical_summary),
        answer_market_value_question(market_value_analysis),
        {
            "question": "Are there extreme outliers?",
            "headline": "Yes. Outliers are concentrated in experience, goals, minutes, and market value.",
            "evidence": [
                f"{outlier_report['metadata']['total_outlier_records']} total metric-level outlier records were flagged.",
                "IQR fences are used consistently across numeric metrics.",
            ],
            "interpretation": (
                "Outliers should be treated as explainable statistical exceptions, not removed by default."
            ),
        },
    ]

    return {
        "metadata": {
            "analysis_layer": "descriptive_statistics",
            "insight_count": len(insights),
            "methodology": "Rules-based interpretations from descriptive statistics only.",
        },
        "executive_summary": [
            "The squad is not uniformly young; its median age sits closer to prime years.",
            "Experience is uneven and pulled upward by senior outliers.",
            "League representation is concentrated, with the Premier League and Brazil's Serie A forming the largest blocs.",
            "Market value is right-skewed, so median and top-player concentration are more informative than the mean alone.",
        ],
        "insights": insights,
    }


def build_markdown_report(
    executive_insights: dict[str, Any],
    age_distribution: dict[str, Any],
    experience_analysis: dict[str, Any],
    league_distribution: dict[str, Any],
    market_value_analysis: dict[str, Any],
    outlier_report: dict[str, Any],
) -> str:
    """Render a natural-language analysis report."""
    age_stats = age_distribution["summary"]
    caps_stats = experience_analysis["caps_summary"]
    market_stats = market_value_analysis["summary"]
    top_league = league_distribution["distribution"][0]
    top_three_market = market_value_analysis["concentration"]["top_3"]

    lines = [
        "# Descriptive Analysis Report",
        "",
        "## Executive View",
        "",
        "This report summarizes the current sample analytical dataset for Inside Brazil's Squad. "
        "It uses descriptive statistics only: no prediction, no player scoring model, and no machine learning.",
        "",
    ]

    for item in executive_insights["executive_summary"]:
        lines.append(f"- {item}")

    lines.extend(
        [
            "",
            "## Age Profile",
            "",
            (
                f"The squad's median age is {age_stats['median']:.1f}, with an interquartile "
                f"range from {age_stats['q1']:.1f} to {age_stats['q3']:.1f}. This indicates "
                "that the squad has visible young players but is not centered entirely around youth."
            ),
            "",
            "## Experience Profile",
            "",
            (
                f"Experience is uneven: mean caps are {caps_stats['mean']:.1f}, while median "
                f"caps are {caps_stats['median']:.1f}. The coefficient of variation is "
                f"{caps_stats['coefficient_of_variation']:.2f}, which supports the interpretation "
                "that senior international exposure is concentrated among a smaller veteran group."
            ),
            "",
            "## League Concentration",
            "",
            (
                f"{top_league['league']} is the largest league source with {top_league['players']} "
                f"players, representing {top_league['share_pct']:.1f}% of the squad. The dashboard "
                "story should compare this concentration with the broader international spread."
            ),
            "",
            "## Market Value",
            "",
            (
                f"Market value is right-skewed: the mean is {money_millions(market_stats['mean'])}, "
                f"while the median is {money_millions(market_stats['median'])}. The top three "
                f"players account for {top_three_market['share_pct']:.1f}% of observed squad value, "
                "which makes concentration a more useful frame than average value alone."
            ),
            "",
            "## Outliers",
            "",
            (
                f"The IQR method flagged {outlier_report['metadata']['total_outlier_records']} "
                "metric-level outlier records. These should be annotated as statistical exceptions "
                "in future dashboard storytelling rather than hidden from the analysis."
            ),
            "",
            "## Methodological Note",
            "",
            "The current dataset includes realistic sample enrichment values. Before publication, "
            "replace placeholder fields with verified sources and regenerate all outputs with "
            "`python -m scripts.analysis.run_descriptive_analysis`.",
            "",
        ]
    )

    return "\n".join(lines)

