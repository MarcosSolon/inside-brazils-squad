const DASHBOARD_DATA_FILES = {
  statisticalSummary: "statistical_summary.json",
  ageDistribution: "age_distribution.json",
  leagueDistribution: "league_distribution.json",
  executiveInsights: "executive_insights.json",
  squadSummary: "squad_summary.json",
  comparativeSummary: "comparative_summary.json",
  historicalTrends: "historical_trends.json",
  transitionAnalysis: "squad_transition_analysis.json",
};

async function fetchJsonWithFallback(fileName) {
  const paths = [`./assets/data/${fileName}`, `../data/processed/${fileName}`];

  for (const path of paths) {
    try {
      const response = await fetch(path, { cache: "no-store" });
      if (response.ok) {
        return await response.json();
      }
    } catch {
      // The next fallback path may work in local file/server contexts.
    }
  }

  throw new Error(`Unable to load ${fileName}`);
}

async function loadDashboardData() {
  const entries = await Promise.all(
    Object.entries(DASHBOARD_DATA_FILES).map(async ([key, fileName]) => [
      key,
      await fetchJsonWithFallback(fileName),
    ])
  );

  return Object.fromEntries(entries);
}

window.loadDashboardData = loadDashboardData;
