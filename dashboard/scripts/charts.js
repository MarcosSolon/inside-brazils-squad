const colors = {
  bg: "#070807",
  text: "#f4f2e9",
  muted: "#b7b5aa",
  quiet: "#777970",
  line: "rgba(230,232,218,0.11)",
  grid: "rgba(230,232,218,0.08)",
  green: "#3ecf8e",
  gold: "#d8b66a",
  blue: "#7ab8d6",
  red: "#cc6f61",
};

const translations = {};

Object.assign(translations, {
  en: {
    nav: {
      brand: "Inside Brazil's Squad",
      mode: "Interactive Football Intelligence",
      context: "Brazil Call-Up",
    },
    hero: {
      eyebrow: "Brazil National Team",
      title: "Inside Brazil's New Era",
      subtitle:
        "Brazil's reset is not just a youth story. The latest squad points to a deeper shift in where players come from, how experience is shared, and where value gathers.",
      navPulse: "Squad Pulse",
      navDistribution: "Distribution Read",
      navExecutive: "Executive View",
      openingRead: "The Thesis",
      players: "Players",
      leagues: "Leagues",
      fallbackInsight:
        "The new era looks less like a clean generational break and more like a reshaping of the squad's structure.",
      byline: "By Marcos Solon",
      authorRole: "Data Analytics & Sports Storytelling",
    },
    kpis: {
      eyebrow: "Squad Pulse",
      title: "The first read is not who made the list. It is how the group is built.",
      avgAge: "Average Age",
      avgCaps: "Average Caps",
      totalMarketValue: "Total Market Value",
      leaguesRepresented: "Leagues Represented",
      typicalPlayer: "Typical player",
      middleBand: "Core age band",
      seniorPull: "Veteran names pull the average upward",
      medianValue: "Typical market value",
      valueTail: "A few high-value players lift the total",
      topTwo: "The two largest league blocs account for {share}% of the squad.",
    },
    charts: {
      eyebrow: "Distribution Read",
      title: "Age and league geography establish the shape of the story.",
      reset: "Reset View",
      ageKicker: "Age Distribution",
      ageTitle: "The center is prime-age, not teenage turnover.",
      leagueKicker: "Club Routes",
      leagueTitle: "The squad is shaped by a few football worlds.",
      ageAnnotation:
        "Average age is {mean}. The typical player is {median}. Hover to see who sits in each age band.",
      leagueAnnotation:
        "{league} has the largest group with {players} players. Select a league to read the bloc.",
      ageAxis: "Age",
      playersAxis: "Players",
      ageBin: "Age band",
      noPlayers: "No players in this bin",
      meanMarker: "Mean",
      medianMarker: "Median",
      share: "of squad",
    },
    league: {
      focus: "League Lens",
      prompt: "Select a league to see which players define that bloc.",
      noRecords: "No player records found for {league}.",
      supplies: "{league} contributes {count} players to this call-up.",
      avgAge: "Avg Age",
      avgCaps: "Avg Caps",
      marketValue: "Market Value",
    },
    era: {
      eyebrow: "Era Comparison",
      title: "From Tite to Ancelotti, the shift is more about shape than age.",
      lens: "Era Read",
      summary:
        "The cleanest read is not a youth revolution. Brazil looks rebuilt through club routes, experience, and value profile.",
      ageKicker: "Age",
      ageTitle: "Average age bends, but never explains the whole story",
      leagueKicker: "League Geography",
      leagueTitle: "The largest league blocs loosen in the current squad",
      experienceKicker: "Experience",
      experienceTitle: "The Diniz dip gives way to a more senior core",
      marketKicker: "Market Value",
      marketTitle: "Total value falls as the portfolio spreads",
      fallbackNarrative:
        "The new-era story is about structure, geography, experience, and value.",
      ageAxis: "Age",
      shareAxis: "Share",
      capsAxis: "Caps",
      valueAxis: "EUR M",
      tite: "Tite era",
      diniz: "Diniz transition",
      ancelotti: "Ancelotti era",
      cards: [
        {
          theme: "Age",
          headline: "The squad is not simply getting younger",
          body:
            "The current average sits close to 2022. The real signal is a wider age mix, with youth and veterans sharing the same frame.",
        },
        {
          theme: "Experience",
          headline: "Experience is less evenly shared",
          body:
            "A few senior players still carry much of the international memory, while a larger group remains comparatively light on caps.",
        },
        {
          theme: "Geography",
          headline: "The map of the squad has shifted",
          body:
            "The biggest club scenes still matter, but the current group is less tied to one dominant European center of gravity.",
        },
      ],
    },
    insights: {
      eyebrow: "Editorial View",
      title: "Four football reads that carry the story forward.",
      brief: "What The Numbers Suggest",
      summary:
        "The reading moves in layers: age, experience, club rhythm, and value. Together, they point to a team reshaped more by environment and responsibility than by birth year.",
      label: "Read {index}",
      readReasoning: "Open evidence note",
      hideReasoning: "Close evidence note",
      fallbackSummary:
        "The first read connects age, experience, geography, and value.",
      cards: [
        {
          headline: "Not a youth revolution",
          body:
            "Young players are visible, but they do not define the center of the roster. The typical player is still in prime years.",
          evidence: [
            "Typical age: {ageMedian} years",
            "Core age band: {ageQ1} to {ageQ3} years",
          ],
          detail:
            "The age chart matters because it separates visibility from structure. A few young names change the mood, but not the whole age profile.",
        },
        {
          headline: "Experience has a long tail",
          body:
            "The average number of caps looks healthy because senior players stretch it upward. The typical player has much less Brazil mileage.",
          evidence: [
            "Average caps: {capsMean}",
            "Typical player: {capsMedian} caps",
          ],
          detail:
            "This is the clearest squad-management tension. Brazil has leadership, but the memory of big international nights is not spread evenly.",
        },
        {
          headline: "The map matters as much as the names",
          body:
            "The squad is international, but not evenly scattered. The largest football environments still shape a major part of the call-up.",
          evidence: [
            "{topLeague} is the largest bloc",
            "Top two league blocs: {topTwoShare}% of the squad",
          ],
          detail:
            "Club geography is a proxy for rhythm, tactical exposure, travel load, and competitive context. It gives the roster a shape beyond positions.",
        },
        {
          headline: "Value sits at the top",
          body:
            "The financial profile is lifted by a small elite tier. The total value is useful, but the typical value tells a calmer story.",
          evidence: [
            "Average value: {marketMean}",
            "Typical value: {marketMedian}",
          ],
          detail:
            "Market value should be read as a landscape, not a leaderboard. The top end changes the scale of the squad more than it describes the whole group.",
        },
      ],
    },
    common: {
      players: "players",
      years: "yrs",
      caps: "caps",
      to: "to",
    },
    errors: {
      loading:
        "Loading the analytical layer from the processed descriptive statistics.",
      dataLayer: "Data Layer",
      offline: "Offline",
      load:
        "The dashboard could not load the analytical JSON layer. Regenerate the data outputs and refresh.",
    },
    conclusion: {
      eyebrow: "Final Interpretation",
      title: "Brazil changed less in age than in squad design.",
      body:
        "The latest call-up does not read like a clean break from the past. It reads like a roster being rebalanced. The age profile still leans toward prime years, experience remains carried by a senior spine, club geography is broad but uneven, and market value is concentrated near the top. The story of the new era is not that Brazil suddenly became young. It is that the squad is being rebuilt through where players compete, how much international weight they carry, and how value gathers around a smaller set of names.",
      closing:
        "That makes this a stronger football intelligence story than a simple generation story.",
    },
    footer: {
      author: "Marcos Solon",
      role: "Data Analytics & Sports Storytelling",
      built: "Built with Python, Plotly, TailwindCSS and editorial data storytelling.",
      photoCredits:
        "Foreground editorial cutouts prepared from user-provided reference imagery.",
      github: "GitHub",
      linkedin: "LinkedIn",
    },
  },
  pt: {
    nav: {
      brand: "Por Dentro da Seleção",
      mode: "Inteligência Interativa de Futebol",
      context: "Convocação do Brasil",
    },
    hero: {
      eyebrow: "Seleção Brasileira",
      title: "Por Dentro da Nova Era do Brasil",
      subtitle:
        "A mudança da Seleção não é só uma história de juventude. A convocação mais recente revela uma troca mais profunda nas trajetórias de clube, no peso da experiência e na forma como o valor se concentra.",
      navPulse: "Pulso do Elenco",
      navDistribution: "Leitura do Perfil",
      navExecutive: "Síntese Editorial",
      openingRead: "Leitura Inicial",
      players: "Jogadores",
      leagues: "Campeonatos",
      fallbackInsight:
        "A nova era parece menos uma ruptura geracional e mais um elenco sendo reorganizado por dentro.",
      byline: "Por Marcos Solon",
      authorRole: "Data Analytics & Sports Storytelling",
    },
    kpis: {
      eyebrow: "Pulso do Elenco",
      title: "A primeira leitura não é quem foi chamado. É como o grupo foi montado.",
      avgAge: "Idade Média",
      avgCaps: "Média de Jogos",
      totalMarketValue: "Valor Total de Mercado",
      leaguesRepresented: "Campeonatos no Elenco",
      typicalPlayer: "Jogador típico",
      middleBand: "Faixa central de idade",
      seniorPull: "Veteranos puxam a média para cima",
      medianValue: "Valor típico de mercado",
      valueTail: "Poucos nomes no topo elevam o total",
      topTwo: "Os dois maiores blocos de campeonatos reúnem {share}% do elenco.",
    },
    charts: {
      eyebrow: "Leitura do Perfil",
      title: "Idade e trajetórias de clube dão o contorno da história.",
      reset: "Limpar seleção",
      ageKicker: "Idade do Elenco",
      ageTitle: "O centro do grupo está no auge, não na renovação adolescente.",
      leagueKicker: "Clubes e Ligas",
      leagueTitle: "A Seleção se forma em poucos ambientes de elite.",
      ageAnnotation:
        "A média é de {mean} anos. O jogador típico tem {median}. Passe o cursor para ver quem aparece em cada faixa.",
      leagueAnnotation:
        "{league} forma o maior bloco, com {players} jogadores. Selecione um campeonato para ler o grupo.",
      ageAxis: "Idade",
      playersAxis: "Jogadores",
      ageBin: "Faixa de idade",
      noPlayers: "Nenhum jogador nesta faixa",
      meanMarker: "Média",
      medianMarker: "Mediana",
      share: "do elenco",
    },
    league: {
      focus: "Leitura do Campeonato",
      prompt: "Selecione um campeonato para ver quais jogadores formam esse bloco.",
      noRecords: "Nenhum registro encontrado para {league}.",
      supplies: "{league} reúne {count} jogadores nesta convocação.",
      avgAge: "Idade Média",
      avgCaps: "Média de Jogos",
      marketValue: "Valor de Mercado",
    },
    era: {
      eyebrow: "Comparação de Eras",
      title: "De Tite a Ancelotti, a mudança está mais no desenho do que na idade.",
      lens: "Leitura da Era",
      summary:
        "A melhor leitura não é uma revolução jovem. O Brasil parece se reorganizar pelas trajetórias de clube, pelo peso da experiência e pelo perfil de valor.",
      ageKicker: "Idade",
      ageTitle: "A idade média oscila, mas não explica tudo",
      leagueKicker: "Trajetórias de Clube",
      leagueTitle: "Os maiores blocos perdem força no elenco atual",
      experienceKicker: "Experiência",
      experienceTitle: "Depois da queda com Diniz, o grupo volta a ter mais rodagem",
      marketKicker: "Valor de Mercado",
      marketTitle: "O valor total cai enquanto o elenco fica mais espalhado",
      fallbackNarrative:
        "A história da nova era passa por desenho do elenco, clubes, experiência e valor.",
      ageAxis: "Idade",
      shareAxis: "Participação",
      capsAxis: "Jogos",
      valueAxis: "EUR mi",
      tite: "Era Tite",
      diniz: "Transição Diniz",
      ancelotti: "Era Ancelotti",
      cards: [
        {
          theme: "Idade",
          headline: "O elenco não ficou simplesmente mais jovem",
          body:
            "A média atual fica perto de 2022. O sinal mais importante é a mistura de idades, com jovens e veteranos dividindo o mesmo retrato.",
        },
        {
          theme: "Experiência",
          headline: "A bagagem não está distribuída por igual",
          body:
            "Alguns jogadores mais rodados ainda concentram boa parte da memória internacional, enquanto um grupo maior chega com menos jogos pela Seleção.",
        },
        {
          theme: "Geografia",
          headline: "O caminho do elenco mudou",
          body:
            "Os principais centros continuam relevantes, mas o grupo atual depende menos de um único eixo europeu dominante.",
        },
      ],
    },
    insights: {
      eyebrow: "Síntese Editorial",
      title: "Quatro leituras de futebol para costurar a história.",
      brief: "O Que Os Números Sugerem",
      summary:
        "A leitura avança em camadas: idade, rodagem, clubes e valor. Juntas, elas mostram uma Seleção mais alterada pelo ambiente competitivo e pela responsabilidade de cada jogador do que pelo ano de nascimento.",
      label: "Leitura {index}",
      readReasoning: "Abrir nota do dado",
      hideReasoning: "Fechar nota",
      fallbackSummary:
        "A primeira leitura conecta idade, experiência, geografia e valor.",
      cards: [
        {
          headline: "Não é uma revolução jovem",
          body:
            "Os jovens aparecem, mas não definem o centro do elenco. O jogador típico ainda está em idade de auge.",
          evidence: [
            "Idade típica: {ageMedian} anos",
            "Faixa central: {ageQ1} a {ageQ3} anos",
          ],
          detail:
            "O gráfico de idade separa percepção de estrutura. Alguns nomes jovens mudam o clima da convocação, mas não deslocam o perfil inteiro do grupo.",
        },
        {
          headline: "A experiência tem cauda longa",
          body:
            "A média de jogos pela Seleção parece robusta porque alguns veteranos esticam o número. O jogador típico tem bem menos bagagem com a camisa do Brasil.",
          evidence: [
            "Média de jogos: {capsMean}",
            "Jogador típico: {capsMedian} jogos",
          ],
          detail:
            "Essa é a tensão mais clara para gestão de elenco. Há liderança, mas a vivência de grandes noites internacionais não está espalhada por igual.",
        },
        {
          headline: "A trajetória dos clubes importa tanto quanto os nomes",
          body:
            "O elenco é internacional, mas não está pulverizado. Os maiores ambientes de futebol ainda moldam uma parte importante da convocação.",
          evidence: [
            "{topLeague} é o maior bloco",
            "Dois maiores blocos: {topTwoShare}% do elenco",
          ],
          detail:
            "A trajetória nos clubes ajuda a ler ritmo competitivo, repertório tático, viagens e contexto. Ela dá forma ao elenco para além das posições.",
        },
        {
          headline: "O valor está no topo",
          body:
            "O perfil financeiro é elevado por uma elite menor. O valor total impressiona, mas o valor típico conta uma história mais contida.",
          evidence: [
            "Valor médio: {marketMean}",
            "Valor típico: {marketMedian}",
          ],
          detail:
            "Valor de mercado deve ser lido como paisagem, não como ranking. O topo muda a escala do elenco mais do que descreve o grupo inteiro.",
        },
      ],
    },
    common: {
      players: "jogadores",
      years: "anos",
      caps: "jogos",
      to: "a",
    },
    errors: {
      loading:
        "Carregando a camada analítica a partir das estatísticas descritivas processadas.",
      dataLayer: "Camada de Dados",
      offline: "Offline",
      load:
        "O dashboard não conseguiu carregar a camada JSON. Regenere os arquivos de dados e atualize a página.",
    },
    conclusion: {
      eyebrow: "Conclusão",
      title: "O Brasil mudou menos na idade e mais no desenho do elenco.",
      body:
        "A convocação mais recente não parece uma ruptura limpa com o passado. Parece um elenco sendo reequilibrado. A idade ainda aponta para jogadores em fase de auge, a experiência segue apoiada em uma espinha dorsal mais veterana, as trajetórias de clube são amplas mas desiguais, e o valor de mercado fica concentrado no topo. A história da nova era não é que o Brasil ficou subitamente jovem. É que a Seleção está sendo reconstruída pelo lugar onde seus jogadores competem, pelo peso internacional que carregam e pela forma como o valor se reúne em menos nomes.",
      closing:
        "Isso transforma a análise em algo mais rico do que uma simples história de geração.",
    },
    footer: {
      author: "Marcos Solon",
      role: "Data Analytics & Sports Storytelling",
      built: "Construído com Python, Plotly, TailwindCSS e narrativa editorial com dados.",
      photoCredits:
        "Recortes editoriais preparados a partir das imagens de referência fornecidas.",
      github: "GitHub",
      linkedin: "LinkedIn",
    },
  },
});

const dashboardState = {
  data: null,
  language: "en",
  selectedLeague: null,
};

const localeByLanguage = {
  en: "en-US",
  pt: "pt-BR",
};

const plotConfig = {
  displayModeBar: false,
  doubleClick: false,
  responsive: true,
  scrollZoom: false,
};

const plotTheme = {
  paper_bgcolor: "rgba(0,0,0,0)",
  plot_bgcolor: "rgba(0,0,0,0)",
  font: {
    color: colors.text,
    family: "Inter, system-ui, sans-serif",
    size: 12,
  },
  margin: { t: 18, r: 20, b: 44, l: 42 },
  showlegend: false,
  hovermode: "closest",
  dragmode: false,
  hoverlabel: {
    bgcolor: "#111412",
    bordercolor: colors.line,
    font: { color: colors.text },
    align: "left",
  },
  transition: {
    duration: 420,
    easing: "cubic-in-out",
  },
};

function getTranslationValue(dictionary, path) {
  return path.split(".").reduce((value, key) => value?.[key], dictionary);
}

function t(path, params = {}) {
  const dictionary = translations[dashboardState.language] || translations.en;
  const fallback = translations.en;
  const template =
    getTranslationValue(dictionary, path) ?? getTranslationValue(fallback, path) ?? path;

  return String(template).replace(/\{(\w+)\}/g, (_, key) => params[key] ?? "");
}

function activeCopy() {
  return translations[dashboardState.language] || translations.en;
}

function interpolate(template, params = {}) {
  return String(template).replace(/\{(\w+)\}/g, (_, key) => params[key] ?? "");
}

function storyParams(data) {
  const stats = data.statisticalSummary.numeric_summary;
  const topLeague = data.leagueDistribution.distribution[0];

  return {
    ageMedian: formatDecimal(stats.age.median),
    ageQ1: formatDecimal(stats.age.q1),
    ageQ3: formatDecimal(stats.age.q3),
    capsMean: formatDecimal(stats.caps.mean),
    capsMedian: formatDecimal(stats.caps.median),
    marketMean: formatMoney(stats.market_value_eur.mean),
    marketMedian: formatMoney(stats.market_value_eur.median),
    topLeague: topLeague.league,
    topTwoShare: formatDecimal(data.leagueDistribution.concentration.top_2.share_pct),
  };
}

function applyTranslations() {
  document.documentElement.lang = dashboardState.language === "pt" ? "pt-BR" : "en";
  document.querySelectorAll("[data-i18n]").forEach((node) => {
    node.textContent = t(node.dataset.i18n);
  });
  document.querySelectorAll("[data-language]").forEach((button) => {
    const isActive = button.dataset.language === dashboardState.language;
    button.classList.toggle("is-active", isActive);
    button.setAttribute("aria-pressed", String(isActive));
  });
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function numberFormatter(options = {}) {
  return new Intl.NumberFormat(localeByLanguage[dashboardState.language], options);
}

function formatDecimal(value, digits = 1) {
  return numberFormatter({
    minimumFractionDigits: digits,
    maximumFractionDigits: digits,
  }).format(Number(value) || 0);
}

function formatMoney(value) {
  const suffix = dashboardState.language === "pt" ? " mi" : "M";
  return `EUR ${formatDecimal((Number(value) || 0) / 1_000_000, 0)}${suffix}`;
}

function getPlayers(data) {
  return data.squadSummary?.players || [];
}

function leagueKey(player) {
  return `${player.league} (${player.country})`;
}

function hexToRgba(hex, alpha) {
  const normalized = hex.replace("#", "");
  const red = parseInt(normalized.slice(0, 2), 16);
  const green = parseInt(normalized.slice(2, 4), 16);
  const blue = parseInt(normalized.slice(4, 6), 16);
  return `rgba(${red},${green},${blue},${alpha})`;
}

function leagueAccent(league = "") {
  const normalized = league.toLowerCase();

  if (normalized.includes("premier league") && normalized.includes("england")) {
    return colors.green;
  }
  if (normalized.includes("serie a")) {
    return colors.gold;
  }
  if (normalized.includes("laliga")) {
    return colors.blue;
  }
  if (normalized.includes("ligue 1")) {
    return colors.red;
  }
  if (normalized.includes("saudi")) {
    return "#9bcf8c";
  }
  if (normalized.includes("russian")) {
    return "#a9a3d8";
  }
  if (normalized.includes("super lig")) {
    return "#b7b5aa";
  }
  return colors.muted;
}

function metricPayload(data) {
  const stats = data.statisticalSummary.numeric_summary;
  const market = stats.market_value_eur;
  const totalMarketValue = (market.mean || 0) * (market.count || 0);

  return [
    {
      id: "age",
      label: t("kpis.avgAge"),
      value: stats.age.mean,
      display: `${formatDecimal(stats.age.mean)} ${t("common.years")}`,
      note: `${t("kpis.typicalPlayer")}: ${formatDecimal(stats.age.median)} ${t(
        "common.years"
      )}. ${t("kpis.middleBand")}: ${formatDecimal(stats.age.q1)} ${t("common.to")} ${formatDecimal(
        stats.age.q3
      )} ${t("common.years")}.`,
      accent: colors.green,
    },
    {
      id: "caps",
      label: t("kpis.avgCaps"),
      value: stats.caps.mean,
      display: formatDecimal(stats.caps.mean),
      note: `${t("kpis.typicalPlayer")}: ${formatDecimal(stats.caps.median)} ${t(
        "common.caps"
      )}. ${t("kpis.seniorPull")}.`,
      accent: colors.blue,
    },
    {
      id: "market",
      label: t("kpis.totalMarketValue"),
      value: totalMarketValue,
      display: formatMoney(totalMarketValue),
      note: `${t("kpis.medianValue")}: ${formatMoney(market.median)}. ${t("kpis.valueTail")}.`,
      accent: colors.gold,
    },
    {
      id: "leagues",
      label: t("kpis.leaguesRepresented"),
      value: data.leagueDistribution.metadata.league_count,
      display: `${data.leagueDistribution.metadata.league_count}`,
      note: t("kpis.topTwo", {
        share: formatDecimal(data.leagueDistribution.concentration.top_2.share_pct),
      }),
      accent: colors.green,
    },
  ];
}

function animateValue(element, endValue, formatter, duration = 1100) {
  const start = performance.now();
  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (prefersReduced) {
    element.textContent = formatter(endValue);
    return;
  }

  function tick(now) {
    const progress = Math.min((now - start) / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    element.textContent = formatter(endValue * eased);

    if (progress < 1) {
      requestAnimationFrame(tick);
    } else {
      element.textContent = formatter(endValue);
    }
  }

  requestAnimationFrame(tick);
}

function renderKpis(data) {
  const container = document.querySelector("#kpiGrid");
  const metrics = metricPayload(data);

  container.innerHTML = metrics
    .map(
      (metric, index) => `
        <article class="metric-card" style="--accent: ${metric.accent}">
          <span>${escapeHtml(metric.label)}</span>
          <strong data-kpi-index="${index}">0</strong>
          <p>${escapeHtml(metric.note)}</p>
        </article>
      `
    )
    .join("");

  metrics.forEach((metric, index) => {
    const element = container.querySelector(`[data-kpi-index="${index}"]`);
    animateValue(element, metric.value, (progressValue) => {
      if (metric.id === "market") {
        return formatMoney(progressValue);
      }
      if (metric.id === "age") {
        return `${formatDecimal(progressValue)} ${t("common.years")}`;
      }
      if (metric.id === "caps") {
        return formatDecimal(progressValue);
      }
      return `${Math.round(progressValue)}`;
    });

    window.setTimeout(() => {
      element.textContent = metric.display;
    }, 1140);
  });
}

function renderHero(data) {
  document.querySelector("#heroInsight").textContent = t("hero.fallbackInsight");
  document.querySelector("#heroPlayers").textContent =
    data.statisticalSummary.metadata.row_count.toString();
  document.querySelector("#heroLeagues").textContent =
    data.leagueDistribution.metadata.league_count.toString();
}

function axisBase() {
  return {
    fixedrange: true,
    showgrid: false,
    zeroline: false,
    showline: false,
    tickfont: { color: colors.muted, size: 11 },
    titlefont: { color: colors.quiet, size: 11 },
  };
}

function playersForAgeBin(players, bin, index, bins) {
  const isLast = index === bins.length - 1;
  return players.filter((player) => {
    const age = Number(player.age);
    return age >= bin.bin_start && (isLast ? age <= bin.bin_end : age < bin.bin_end);
  });
}

function ageHoverText(players) {
  if (!players.length) {
    return t("charts.noPlayers");
  }

  return players
    .map(
      (player) =>
        `${escapeHtml(player.player)} | ${player.age} ${t("common.years")} | ${escapeHtml(
          player.club
        )} | ${player.caps} ${t("common.caps")}`
    )
    .join("<br>");
}

function renderAgeChart(data) {
  const payload = data.ageDistribution;
  const players = getPlayers(data);
  const bins = payload.histogram_bins;
  const centers = bins.map((bin) => (bin.bin_start + bin.bin_end) / 2);
  const labels = bins.map((bin) => `${bin.bin_start}-${bin.bin_end}`);
  const counts = bins.map((bin) => bin.count);
  const hoverPlayers = bins.map((bin, index) =>
    ageHoverText(playersForAgeBin(players, bin, index, bins))
  );
  const mean = payload.summary.mean;
  const median = payload.summary.median;
  const maxCount = Math.max(...counts);

  document.querySelector("#ageChartAnnotation").textContent = t("charts.ageAnnotation", {
    mean: formatDecimal(mean),
    median: formatDecimal(median),
  });

  Plotly.newPlot(
    "ageDistributionChart",
    [
      {
        x: centers,
        y: counts,
        type: "bar",
        customdata: labels.map((label, index) => [label, hoverPlayers[index]]),
        hovertemplate:
          `<b>${t("charts.ageBin")} %{customdata[0]}</b><br>` +
          `%{y} ${t("common.players")}<br><br>%{customdata[1]}<extra></extra>`,
        marker: {
          color: counts.map((count) =>
            count === maxCount ? "rgba(62,207,142,0.92)" : "rgba(122,184,214,0.5)"
          ),
          line: { color: "rgba(244,242,233,0.14)", width: 1 },
        },
      },
    ],
    {
      ...plotTheme,
      bargap: 0.08,
      xaxis: {
        ...axisBase(),
        title: t("charts.ageAxis"),
        tickvals: centers,
        ticktext: labels,
      },
      yaxis: {
        ...axisBase(),
        title: t("charts.playersAxis"),
        gridcolor: colors.grid,
        showgrid: true,
      },
      shapes: [
        markerLine(mean, "rgba(216,182,106,0.98)", 3.5, "solid"),
        markerLine(median, "rgba(244,242,233,0.94)", 3, "dash"),
      ],
      annotations: [
        markerAnnotation(mean, t("charts.meanMarker"), "rgba(216,182,106,0.95)", maxCount),
        markerAnnotation(median, t("charts.medianMarker"), "rgba(244,242,233,0.9)", maxCount * 0.82),
      ],
    },
    plotConfig
  );
}

function markerLine(x, color, width = 3, dash = "solid") {
  return {
    type: "line",
    x0: x,
    x1: x,
    y0: 0,
    y1: 1,
    yref: "paper",
    line: { color, width, dash },
  };
}

function markerAnnotation(x, text, color, y) {
  return {
    x,
    y,
    text,
    showarrow: false,
    bgcolor: "rgba(7,8,7,0.78)",
    bordercolor: color,
    borderpad: 4,
    borderwidth: 1,
    font: { color, size: 12 },
    yanchor: "bottom",
  };
}

function leagueColors(rows, selectedLeague = null) {
  return rows
    .map((row) => {
      if (selectedLeague) {
        return row.league === selectedLeague
          ? hexToRgba(leagueAccent(row.league), 0.96)
          : "rgba(244,242,233,0.16)";
      }

      const opacity = row.rank === 1 ? 0.62 : row.rank === 2 ? 0.48 : 0.34;
      return hexToRgba(leagueAccent(row.league), opacity);
    })
    .reverse();
}

function renderLeagueChart(data) {
  const rows = data.leagueDistribution.distribution;

  document.querySelector("#leagueChartAnnotation").textContent = t("charts.leagueAnnotation", {
    league: rows[0].league,
    players: rows[0].players,
  });

  Plotly.newPlot(
    "leagueDistributionChart",
    [
      {
        x: rows.map((row) => row.players).reverse(),
        y: rows.map((row) => row.league).reverse(),
        type: "bar",
        orientation: "h",
        customdata: rows.map((row) => row.share_pct).reverse(),
        hovertemplate: `%{y}<br>%{x} ${t("common.players")}<br>%{customdata:.1f}% ${t(
          "charts.share"
        )}<extra></extra>`,
        marker: {
          color: leagueColors(rows, dashboardState.selectedLeague),
          line: { color: "rgba(244,242,233,0.1)", width: 1 },
        },
      },
    ],
    {
      ...plotTheme,
      margin: { t: 14, r: 18, b: 38, l: 156 },
      clickmode: "event",
      xaxis: {
        ...axisBase(),
        title: t("charts.playersAxis"),
        showgrid: true,
        gridcolor: colors.grid,
        dtick: 2,
      },
      yaxis: {
        ...axisBase(),
        automargin: true,
      },
    },
    plotConfig
  ).then((chart) => {
    chart.removeAllListeners?.("plotly_click");
    chart.on("plotly_click", (event) => {
      const selectedLeague = event.points?.[0]?.y;
      if (selectedLeague) {
        setSelectedLeague(selectedLeague);
      }
    });
  });

  updateLeagueDetail(data, dashboardState.selectedLeague);
  updateResetButton();
}

function updateResetButton() {
  const button = document.querySelector("#resetViewButton");
  if (!button) {
    return;
  }
  button.disabled = !dashboardState.selectedLeague;
  button.textContent = t("charts.reset");
}

function clearLeagueSelection() {
  dashboardState.selectedLeague = null;

  if (dashboardState.data) {
    const rows = dashboardState.data.leagueDistribution.distribution;
    Plotly.restyle("leagueDistributionChart", {
      "marker.color": [leagueColors(rows)],
    });
    updateLeagueDetail(dashboardState.data, null);
  }

  updateResetButton();
}

function setSelectedLeague(selectedLeague) {
  dashboardState.selectedLeague = selectedLeague;

  if (!dashboardState.data) {
    return;
  }

  const rows = dashboardState.data.leagueDistribution.distribution;
  Plotly.restyle("leagueDistributionChart", {
    "marker.color": [leagueColors(rows, selectedLeague)],
  });
  updateLeagueDetail(dashboardState.data, selectedLeague);
  updateResetButton();
}

function updateLeagueDetail(data, selectedLeague) {
  const panel = document.querySelector("#leagueDetailPanel");

  if (!selectedLeague) {
    panel.classList.remove("has-selection");
    panel.style.removeProperty("--selected-accent");
    panel.innerHTML = `
      <span>${t("league.focus")}</span>
      <p>${t("league.prompt")}</p>
    `;
    return;
  }

  const players = getPlayers(data).filter((player) => leagueKey(player) === selectedLeague);
  const accent = leagueAccent(selectedLeague);
  panel.classList.add("has-selection");
  panel.style.setProperty("--selected-accent", accent);

  if (!players.length) {
    panel.innerHTML = `
      <span>${t("league.focus")}</span>
      <p>${t("league.noRecords", { league: escapeHtml(selectedLeague) })}</p>
    `;
    return;
  }

  const averageAge = average(players, "age");
  const averageCaps = average(players, "caps");
  const totalMarketValue = players.reduce(
    (total, player) => total + (Number(player.market_value_eur) || 0),
    0
  );

  panel.innerHTML = `
    <span>${t("league.focus")}</span>
    <p>${t("league.supplies", {
      league: `<strong>${escapeHtml(selectedLeague)}</strong>`,
      count: players.length,
    })}</p>
    <div class="league-detail-grid">
      <div><span class="detail-label">${t("league.avgAge")}</span><strong>${formatDecimal(
        averageAge
      )}</strong></div>
      <div><span class="detail-label">${t("league.avgCaps")}</span><strong>${formatDecimal(
        averageCaps
      )}</strong></div>
      <div><span class="detail-label">${t("league.marketValue")}</span><strong>${formatMoney(
        totalMarketValue
      )}</strong></div>
    </div>
    <div class="player-strip">
      ${players.map((player) => `<span>${escapeHtml(player.player)}</span>`).join("")}
    </div>
  `;
}

function average(rows, key) {
  const values = rows.map((row) => Number(row[key])).filter((value) => Number.isFinite(value));
  if (!values.length) {
    return 0;
  }
  return values.reduce((total, value) => total + value, 0) / values.length;
}

function renderInsights(data) {
  const copy = activeCopy();
  const params = storyParams(data);
  const insights = copy.insights.cards;

  document.querySelector("#executiveSummary").textContent =
    interpolate(copy.insights.summary, params) || t("insights.fallbackSummary");

  document.querySelector("#executiveInsights").innerHTML = insights
    .map(
      (insight, index) => `
        <article class="insight-card">
          <span>${t("insights.label", { index: String(index + 1).padStart(2, "0") })}</span>
          <h3>${escapeHtml(interpolate(insight.headline, params))}</h3>
          <p>${escapeHtml(interpolate(insight.body, params))}</p>
          <ul class="insight-evidence">
            ${insight.evidence
              .map((item) => `<li>${escapeHtml(interpolate(item, params))}</li>`)
              .join("")}
          </ul>
          <button class="insight-reasoning-toggle" type="button" aria-expanded="false">
            ${t("insights.readReasoning")}
          </button>
          <div class="insight-reasoning">
            <div>
              <p>${escapeHtml(interpolate(insight.detail, params))}</p>
            </div>
          </div>
        </article>
      `
    )
    .join("");

  setupInsightToggles();
}

function eraYear(row) {
  const id = row.squad_id || row.squad_label || "";
  if (id.includes("2022")) {
    return "2022";
  }
  if (id.includes("2023")) {
    return "2023";
  }
  return "2026";
}

function eraLabel(row) {
  const id = row.squad_id || "";
  if (id.includes("2022")) {
    return t("era.tite");
  }
  if (id.includes("2023")) {
    return t("era.diniz");
  }
  return t("era.ancelotti");
}

function trendArrays(series) {
  const sorted = [...series].sort((left, right) => eraYear(left).localeCompare(eraYear(right)));
  return {
    x: sorted.map(eraYear),
    y: sorted.map((row) => row.value),
    customdata: sorted.map((row) => [row.squad_label, eraLabel(row)]),
  };
}

function miniTrendLayout(yTitle, suffix = "") {
  return {
    ...plotTheme,
    margin: { t: 8, r: 12, b: 36, l: 44 },
    xaxis: {
      ...axisBase(),
      type: "category",
      categoryorder: "array",
      categoryarray: ["2022", "2023", "2026"],
      tickmode: "array",
      tickvals: ["2022", "2023", "2026"],
      ticktext: ["2022", "2023", "2026"],
      showline: true,
      linecolor: "rgba(244,242,233,0.16)",
    },
    yaxis: {
      ...axisBase(),
      title: yTitle,
      showgrid: true,
      gridcolor: "rgba(230,232,218,0.06)",
      ticksuffix: suffix,
    },
  };
}

function renderMiniTrendChart(elementId, series, yTitle, color, options = {}) {
  const arrays = trendArrays(series);
  const yValues = options.valueTransform ? arrays.y.map(options.valueTransform) : arrays.y;

  Plotly.newPlot(
    elementId,
    [
      {
        x: arrays.x,
        y: yValues,
        customdata: arrays.customdata,
        type: "scatter",
        mode: "lines+markers",
        fill: "tozeroy",
        fillcolor: hexToRgba(color, 0.08),
        line: { color, width: 4, shape: "linear" },
        marker: {
          color,
          size: [10, 10, 13],
          line: { color: colors.text, width: 1.4 },
        },
        hovertemplate: `<b>%{x}</b><br>%{customdata[1]}<br>${yTitle}: %{y:.1f}${
          options.hoverSuffix || ""
        }<extra></extra>`,
      },
    ],
    miniTrendLayout(yTitle, options.axisSuffix || ""),
    plotConfig
  );
}

function renderComparativeSection(data) {
  const copy = activeCopy();
  const trends = data.historicalTrends;
  const insights = copy.era.cards;

  document.querySelector("#eraNarrative").textContent =
    copy.era.summary || t("era.fallbackNarrative");

  document.querySelector("#eraInsightStack").innerHTML = insights
    .slice(0, 3)
    .map(
      (insight) => `
        <article class="era-insight-card">
          <span>${escapeHtml(insight.theme)}</span>
          <h3>${escapeHtml(insight.headline)}</h3>
          <p>${escapeHtml(insight.body)}</p>
        </article>
      `
    )
    .join("");

  renderMiniTrendChart("ageEvolutionChart", trends.age_evolution, t("era.ageAxis"), colors.green);
  renderMiniTrendChart(
    "leagueConcentrationChart",
    trends.league_concentration_evolution,
    t("era.shareAxis"),
    colors.gold,
    { axisSuffix: "%", hoverSuffix: "%" }
  );
  renderMiniTrendChart(
    "experienceEvolutionChart",
    trends.experience_evolution,
    t("era.capsAxis"),
    colors.blue
  );
  renderMiniTrendChart(
    "marketValueEvolutionChart",
    trends.market_value_evolution,
    t("era.valueAxis"),
    colors.green,
    {
      valueTransform: (value) => value / 1_000_000,
      hoverSuffix: dashboardState.language === "pt" ? " mi" : "M",
    }
  );
}

function setupInsightToggles() {
  document.querySelectorAll(".insight-reasoning-toggle").forEach((button) => {
    button.addEventListener("click", () => {
      const card = button.closest(".insight-card");
      const isExpanded = card.classList.toggle("is-expanded");
      button.setAttribute("aria-expanded", String(isExpanded));
      button.textContent = isExpanded
        ? t("insights.hideReasoning")
        : t("insights.readReasoning");
    });
  });
}

function setupNavigation() {
  document.querySelectorAll("[data-scroll-target]").forEach((anchor) => {
    anchor.addEventListener("click", (event) => {
      event.preventDefault();
      const target = document.getElementById(anchor.dataset.scrollTarget);
      target?.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
}

function setupLanguageToggle() {
  document.querySelectorAll("[data-language]").forEach((button) => {
    button.addEventListener("click", () => {
      const nextLanguage = button.dataset.language;
      if (!translations[nextLanguage] || nextLanguage === dashboardState.language) {
        return;
      }

      dashboardState.language = nextLanguage;
      renderDashboardContent();
    });
  });
}

function setupResetButton() {
  document.querySelector("#resetViewButton")?.addEventListener("click", clearLeagueSelection);
}

function setupScrollReveal() {
  const revealNodes = document.querySelectorAll(".reveal");

  if (!("IntersectionObserver" in window)) {
    revealNodes.forEach((node) => node.classList.add("is-visible"));
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12 }
  );

  revealNodes.forEach((node) => observer.observe(node));
}

function setupForegroundDepth() {
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    return;
  }

  const hero = document.querySelector(".hero-section");
  const conclusion = document.querySelector(".conclusion-section");
  let ticking = false;

  const applyDepth = () => {
    const viewportHeight = window.innerHeight || 1;

    [
      { section: hero, property: "--hero-depth", strength: 14 },
      { section: conclusion, property: "--conclusion-depth", strength: 12 },
    ].forEach(({ section, property, strength }) => {
      if (!section) {
        return;
      }

      const rect = section.getBoundingClientRect();
      const progress = Math.max(-1, Math.min(1, (viewportHeight / 2 - rect.top) / viewportHeight));
      section.style.setProperty(property, `${(progress * strength).toFixed(2)}px`);
    });

    ticking = false;
  };

  const requestDepth = () => {
    if (!ticking) {
      window.requestAnimationFrame(applyDepth);
      ticking = true;
    }
  };

  applyDepth();
  window.addEventListener("scroll", requestDepth, { passive: true });
  window.addEventListener("resize", requestDepth);
}

function renderDashboardContent() {
  applyTranslations();

  if (!dashboardState.data) {
    return;
  }

  renderHero(dashboardState.data);
  renderKpis(dashboardState.data);
  renderAgeChart(dashboardState.data);
  renderLeagueChart(dashboardState.data);
  renderComparativeSection(dashboardState.data);
  renderInsights(dashboardState.data);
}

function handleLoadError(error) {
  document.querySelector("#heroInsight").textContent = t("errors.load");
  document.querySelector("#kpiGrid").innerHTML = `
    <article class="metric-card">
      <span>${t("errors.dataLayer")}</span>
      <strong>${t("errors.offline")}</strong>
      <p>${escapeHtml(error.message)}</p>
    </article>
  `;
}

async function initializeDashboard() {
  applyTranslations();
  setupNavigation();
  setupLanguageToggle();
  setupResetButton();
  setupScrollReveal();
  setupForegroundDepth();

  try {
    dashboardState.data = await window.loadDashboardData();
    renderDashboardContent();
  } catch (error) {
    handleLoadError(error);
  }
}

window.addEventListener("DOMContentLoaded", initializeDashboard);
