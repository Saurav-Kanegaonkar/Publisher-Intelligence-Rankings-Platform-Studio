const currency = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 0
});

const number = new Intl.NumberFormat("en-US");

const state = {
  payload: null,
  view: "roadmap"
};

const views = {
  roadmap: document.querySelector("#roadmapSurface"),
  ops: document.querySelector("#opsSurface"),
  commercial: document.querySelector("#commercialSurface")
};

function scoreClass(value) {
  if (value >= 80) return "strong";
  if (value >= 65) return "watch";
  return "risk";
}

function renderSummary(summary) {
  const metrics = [
    ["Franchises", number.format(summary.franchise_count), `${number.format(summary.annual_launches)} annual launches`],
    ["Data readiness", `${summary.avg_data_readiness}%`, "portfolio average"],
    ["Methodology trust", `${summary.avg_methodology_trust}%`, "controls and drift"],
    ["AI accuracy", `${summary.classification_accuracy}%`, `${summary.review_rate}% review rate`],
    ["Blocked value", currency.format(summary.estimated_revenue_blocked), `${number.format(summary.manual_hours_blocked)} hours`],
    ["Top score", summary.top_score, summary.top_franchise]
  ];

  document.querySelector("#summaryGrid").innerHTML = metrics.map(([label, value, note]) => `
    <div>
      <dt>${label}</dt>
      <dd>${value}</dd>
      <span>${note}</span>
    </div>
  `).join("");
}

function renderRoadmap(payload) {
  const topRows = payload.roadmap.slice(0, 7);
  document.querySelector("#roadmapQueue").innerHTML = topRows.map((row, index) => `
    <article class="queue-row">
      <div class="rank">${index + 1}</div>
      <div>
        <h4>${row.franchise_name}</h4>
        <p>${row.vertical} | ${row.maturity} | ${row.recommended_bet}</p>
      </div>
      <div class="score ${scoreClass(row.roadmap_score)}">${row.roadmap_score}</div>
    </article>
  `).join("");

  const top = topRows[0];
  const blockers = topRows.reduce((sum, row) => sum + Number(row.release_blockers), 0);
  const revenue = topRows.reduce((sum, row) => sum + Number(row.estimated_revenue_blocked), 0);
  document.querySelector("#decisionBrief").innerHTML = `
    <div class="brief-callout">
      <span>Recommended first bet</span>
      <strong>${top.franchise_name}</strong>
      <p>Prioritize ${top.recommended_bet.toLowerCase()} because the franchise combines strong sales pull with ${top.release_blockers} release blockers and ${currency.format(top.estimated_revenue_blocked)} in modeled commercial delay.</p>
    </div>
    <div class="brief-grid">
      <div><span>Top-seven blockers</span><strong>${blockers}</strong></div>
      <div><span>Delayed value</span><strong>${currency.format(revenue)}</strong></div>
      <div><span>Best package readiness</span><strong>${top.best_package_readiness}</strong></div>
      <div><span>Cycle time</span><strong>${top.workflow_cycle_days} days</strong></div>
    </div>
  `;
}

function renderOps(payload) {
  document.querySelector("#methodologyQueue").innerHTML = payload.methodologyQueue.slice(0, 8).map(row => `
    <article class="control-row">
      <div>
        <h4>${row.control_name}</h4>
        <p>${row.franchise_id} | ${row.control_group} | ${row.owner}</p>
      </div>
      <span>${row.fix_priority_score}</span>
    </article>
  `).join("");

  document.querySelector("#aiReviewQueue").innerHTML = payload.aiReviewQueue.slice(0, 8).map(row => `
    <article class="control-row">
      <div>
        <h4>${row.failure_mode}</h4>
        <p>${row.case_id} | ${row.input_type} | ${row.predicted_label} vs ${row.actual_label}</p>
      </div>
      <span>${row.confidence_pct}%</span>
    </article>
  `).join("");

  const byStage = payload.workflowEvents.reduce((acc, row) => {
    acc[row.stage] = acc[row.stage] || { hours: 0, revenue: 0, high: 0 };
    acc[row.stage].hours += Number(row.manual_hours_blocked);
    acc[row.stage].revenue += Number(row.estimated_revenue_blocked);
    acc[row.stage].high += row.severity === "High" ? 1 : 0;
    return acc;
  }, {});

  const maxHours = Math.max(...Object.values(byStage).map(row => row.hours));
  document.querySelector("#workflowBottlenecks").innerHTML = Object.entries(byStage)
    .sort((a, b) => b[1].hours - a[1].hours)
    .map(([stage, row]) => `
      <article class="bar-row">
        <div>
          <strong>${stage}</strong>
          <span>${Math.round(row.hours)} hours | ${currency.format(row.revenue)} delayed | ${row.high} high severity</span>
        </div>
        <div class="bar-track"><span style="width:${Math.round((row.hours / maxHours) * 100)}%"></span></div>
      </article>
    `).join("");
}

function renderCommercial(payload) {
  document.querySelector("#packageGrid").innerHTML = payload.packageReadiness.slice(0, 9).map(row => `
    <article class="package-card">
      <div class="package-head">
        <span>${row.commercial_motion}</span>
        <strong class="${scoreClass(row.readiness_score)}">${row.readiness_score}</strong>
      </div>
      <h3>${row.package_name}</h3>
      <p>${row.buyer}</p>
      <dl>
        <div><dt>Revenue</dt><dd>${row.revenue_potential_score}</dd></div>
        <div><dt>Sales fit</dt><dd>${row.sales_fit_score}</dd></div>
        <div><dt>Effort</dt><dd>${row.implementation_effort_score}</dd></div>
      </dl>
      <footer>Next gap: ${row.primary_gap}</footer>
    </article>
  `).join("");
}

function setView(view) {
  state.view = view;
  document.querySelectorAll(".tab").forEach(button => {
    button.classList.toggle("active", button.dataset.view === view);
  });
  Object.entries(views).forEach(([key, element]) => {
    element.classList.toggle("active", key === view);
  });
}

async function init() {
  const response = await fetch("analysis/outputs/app_payload.json");
  state.payload = await response.json();
  renderSummary(state.payload.summary);
  renderRoadmap(state.payload);
  renderOps(state.payload);
  renderCommercial(state.payload);
  document.querySelectorAll(".tab").forEach(button => {
    button.addEventListener("click", () => setView(button.dataset.view));
  });
}

init();
