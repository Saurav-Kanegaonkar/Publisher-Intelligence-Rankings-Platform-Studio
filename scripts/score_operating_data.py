import csv
import json
import math
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUTS = ROOT / "analysis" / "outputs"
ANALYSIS = ROOT / "analysis"
DOCS = ROOT / "docs" / "images"
SRC = ROOT / "src"

random.seed(42)


def write_csv(path, rows, fieldnames):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_text(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")


def clamp(value, low, high):
    return max(low, min(high, value))


def pct(value):
    return round(value, 1)


verticals = [
    ("Wealth", "Global", "Mature", 92, 81, 88, 35),
    ("Entrepreneurship", "Global", "Mature", 86, 78, 85, 30),
    ("Creators", "United States", "Growth", 78, 67, 77, 24),
    ("Leadership", "Global", "Mature", 84, 74, 83, 26),
    ("Careers", "United States", "Scale", 89, 70, 76, 32),
    ("Education", "United States", "Scale", 80, 62, 71, 24),
    ("Sports business", "Global", "Scale", 82, 73, 80, 23),
    ("AI and innovation", "Global", "Growth", 91, 58, 74, 21),
    ("Luxury", "Global", "Emerging", 74, 61, 70, 18),
    ("Personal finance", "United States", "Scale", 87, 69, 79, 28),
    ("Healthcare business", "United States", "Emerging", 71, 55, 66, 17),
    ("Sustainability", "Global", "Growth", 76, 57, 73, 19),
]

franchises = []
for i, (vertical, geography, maturity, demand, data_readiness, trust, requests) in enumerate(verticals, 1):
    complexity = clamp(round(random.gauss(66 if maturity == "Mature" else 73, 8)), 45, 92)
    cycle_days = clamp(round(random.gauss(64 if maturity == "Mature" else 83, 12)), 42, 118)
    manual_hours = clamp(round(random.gauss(240 if maturity == "Mature" else 360, 72)), 140, 620)
    launch_count = clamp(round(random.gauss(10 if maturity == "Mature" else 6, 2)), 3, 15)
    franchises.append(
        {
            "franchise_id": f"FR-{i:03d}",
            "franchise_name": f"{vertical} intelligence franchise",
            "vertical": vertical,
            "geography": geography,
            "maturity": maturity,
            "sales_demand_score": demand,
            "data_readiness_score": data_readiness,
            "methodology_trust_score": trust,
            "methodology_complexity": complexity,
            "annual_launches": launch_count,
            "workflow_cycle_days": cycle_days,
            "manual_research_hours": manual_hours,
            "licensed_data_requests_qtr": requests + random.randint(-4, 7),
            "data_rights_status": random.choice(["Clear", "Review", "Mixed"]) if maturity != "Mature" else random.choice(["Clear", "Clear", "Review"]),
            "next_release": random.choice(["Q3 2026", "Q4 2026", "Q1 2027"]),
        }
    )

stages = [
    ("Nomination intake", 0.18),
    ("Research validation", 0.24),
    ("Methodology scoring", 0.2),
    ("Editorial review", 0.14),
    ("Structured data publish", 0.14),
    ("Commercial packaging", 0.1),
]
workflow_events = []
for franchise in franchises:
    for week in range(1, 13):
        stage, stage_weight = random.choices(stages, weights=[s[1] for s in stages])[0]
        severity = random.choices(["Low", "Medium", "High"], weights=[0.44, 0.38, 0.18])[0]
        base_hours = {"Low": 4, "Medium": 11, "High": 24}[severity]
        blocked = round(base_hours * random.uniform(0.7, 1.65), 1)
        revenue = 0 if severity == "Low" else round(blocked * franchise["sales_demand_score"] * random.uniform(18, 55))
        workflow_events.append(
            {
                "event_id": f"EV-{franchise['franchise_id']}-{week:02d}",
                "franchise_id": franchise["franchise_id"],
                "week": f"2026-W{week + 12:02d}",
                "stage": stage,
                "severity": severity,
                "exception_type": random.choice(
                    [
                        "Missing source provenance",
                        "Inconsistent entity matching",
                        "Late stakeholder feedback",
                        "Manual spreadsheet reconciliation",
                        "Rights approval pending",
                        "Methodology field drift",
                    ]
                ),
                "manual_hours_blocked": blocked,
                "estimated_revenue_blocked": int(revenue),
            }
        )

controls = []
control_names = [
    "entity legal name",
    "public profile url",
    "category taxonomy",
    "geography",
    "scoring input",
    "scoring source date",
    "researcher attestation",
    "editorial review flag",
    "rights status",
    "publish date",
    "list rank",
    "methodology version",
]
for franchise in franchises:
    for control in control_names:
        is_rights = "rights" in control or "source" in control
        completeness = clamp(round(random.gauss(franchise["data_readiness_score"] - (9 if is_rights else 2), 9)), 42, 99)
        drift = clamp(round(random.gauss(100 - franchise["methodology_trust_score"] + (8 if "version" in control else 0), 7)), 1, 55)
        controls.append(
            {
                "franchise_id": franchise["franchise_id"],
                "control_name": control,
                "control_group": "Rights and provenance" if is_rights else "Canonical ranking schema",
                "completeness_pct": completeness,
                "methodology_drift_score": drift,
                "owner": random.choice(["Research Ops", "Editorial", "Data Platform", "Product"]),
                "release_blocker": "Yes" if completeness < 68 or drift > 35 else "No",
            }
        )

packages = []
offer_templates = [
    ("Licensed list data", "Data licensing", 72, 82, 41),
    ("Enterprise ranking feed", "Enterprise subscription", 84, 73, 58),
    ("Vertical intelligence brief", "Subscription", 68, 77, 36),
    ("Accolade verification portal", "Licensing workflow", 79, 69, 49),
    ("Sales-ready methodology packet", "Sales enablement", 62, 88, 27),
    ("Regional expansion bundle", "International licensing", 58, 71, 44),
]
for i in range(30):
    franchise = random.choice(franchises)
    name, motion, value, fit, effort = random.choice(offer_templates)
    readiness = clamp(round((franchise["data_readiness_score"] * 0.34) + (franchise["methodology_trust_score"] * 0.26) + (fit * 0.24) + ((100 - effort) * 0.16) + random.gauss(0, 5)), 28, 95)
    packages.append(
        {
            "package_id": f"PKG-{i + 1:03d}",
            "franchise_id": franchise["franchise_id"],
            "package_name": f"{franchise['vertical']} {name}",
            "commercial_motion": motion,
            "buyer": random.choice(["Enterprise strategy team", "Agency partner", "Data licensing buyer", "Recognized honoree", "Internal sales team"]),
            "revenue_potential_score": clamp(round(random.gauss(value, 10)), 35, 96),
            "sales_fit_score": clamp(round(random.gauss(fit, 8)), 30, 96),
            "implementation_effort_score": clamp(round(random.gauss(effort, 9)), 18, 88),
            "readiness_score": readiness,
            "primary_gap": random.choice(["Pricing model", "Rights clearance", "Schema coverage", "Sales collateral", "API delivery", "Methodology explainer"]),
        }
    )

classification_rows = []
labels = ["Executive", "Founder", "Creator", "Investor", "Company", "Institution"]
for i in range(180):
    franchise = random.choice(franchises)
    actual = random.choice(labels)
    confidence = clamp(random.betavariate(7, 2) * 100 - random.choice([0, 0, 0, 12, 20]), 36, 99)
    predicted = actual if confidence > 63 or random.random() > 0.22 else random.choice([label for label in labels if label != actual])
    classification_rows.append(
        {
            "case_id": f"CLS-{i + 1:03d}",
            "franchise_id": franchise["franchise_id"],
            "input_type": random.choice(["Nomination form", "Research note", "Public profile", "Company database", "Editorial spreadsheet"]),
            "actual_label": actual,
            "predicted_label": predicted,
            "confidence_pct": round(confidence, 1),
            "needs_human_review": "Yes" if confidence < 72 or actual != predicted else "No",
            "failure_mode": "None" if actual == predicted and confidence >= 72 else random.choice(["Ambiguous role", "Duplicate entity", "Weak source text", "Category overlap"]),
        }
    )


def franchise_rollups():
    events_by_franchise = {}
    for event in workflow_events:
        bucket = events_by_franchise.setdefault(event["franchise_id"], {"hours": 0, "revenue": 0, "high": 0, "events": 0})
        bucket["hours"] += float(event["manual_hours_blocked"])
        bucket["revenue"] += int(event["estimated_revenue_blocked"])
        bucket["high"] += 1 if event["severity"] == "High" else 0
        bucket["events"] += 1

    blockers_by_franchise = {}
    for control in controls:
        bucket = blockers_by_franchise.setdefault(control["franchise_id"], {"blockers": 0, "controls": 0})
        bucket["blockers"] += 1 if control["release_blocker"] == "Yes" else 0
        bucket["controls"] += 1

    package_by_franchise = {}
    for package in packages:
        bucket = package_by_franchise.setdefault(package["franchise_id"], {"max_readiness": 0, "max_revenue": 0, "count": 0})
        bucket["max_readiness"] = max(bucket["max_readiness"], int(package["readiness_score"]))
        bucket["max_revenue"] = max(bucket["max_revenue"], int(package["revenue_potential_score"]))
        bucket["count"] += 1

    rows = []
    for franchise in franchises:
        event_rollup = events_by_franchise[franchise["franchise_id"]]
        blocker_rollup = blockers_by_franchise[franchise["franchise_id"]]
        package_rollup = package_by_franchise.get(franchise["franchise_id"], {"max_readiness": 0, "max_revenue": 0, "count": 0})
        platform_score = (
            franchise["sales_demand_score"] * 0.22
            + franchise["data_readiness_score"] * 0.22
            + franchise["methodology_trust_score"] * 0.18
            + package_rollup["max_readiness"] * 0.16
            + (100 - min(franchise["workflow_cycle_days"], 100)) * 0.1
            + min(event_rollup["revenue"] / 8500, 100) * 0.12
        )
        score = round(platform_score, 1)
        rows.append(
            {
                "franchise_id": franchise["franchise_id"],
                "franchise_name": franchise["franchise_name"],
                "vertical": franchise["vertical"],
                "maturity": franchise["maturity"],
                "roadmap_score": score,
                "sales_demand_score": franchise["sales_demand_score"],
                "data_readiness_score": franchise["data_readiness_score"],
                "methodology_trust_score": franchise["methodology_trust_score"],
                "workflow_cycle_days": franchise["workflow_cycle_days"],
                "manual_hours_blocked": round(event_rollup["hours"], 1),
                "estimated_revenue_blocked": event_rollup["revenue"],
                "release_blockers": blocker_rollup["blockers"],
                "package_count": package_rollup["count"],
                "best_package_readiness": package_rollup["max_readiness"],
                "recommended_bet": "Scale package" if score >= 78 else "Fix data model" if blocker_rollup["blockers"] > 3 else "Automate workflow",
            }
        )
    return sorted(rows, key=lambda row: row["roadmap_score"], reverse=True)


roadmap = franchise_rollups()
methodology_queue = sorted(
    [
        {
            **control,
            "fix_priority_score": round((100 - int(control["completeness_pct"])) * 0.55 + int(control["methodology_drift_score"]) * 0.45, 1),
        }
        for control in controls
        if control["release_blocker"] == "Yes"
    ],
    key=lambda row: row["fix_priority_score"],
    reverse=True,
)[:40]
package_readiness = sorted(packages, key=lambda row: (int(row["readiness_score"]), int(row["revenue_potential_score"])), reverse=True)
ai_review_queue = sorted(
    [row for row in classification_rows if row["needs_human_review"] == "Yes"],
    key=lambda row: float(row["confidence_pct"]),
)[:40]

total_hours = sum(float(row["manual_hours_blocked"]) for row in workflow_events)
total_revenue_blocked = sum(int(row["estimated_revenue_blocked"]) for row in workflow_events)
avg_readiness = sum(int(row["data_readiness_score"]) for row in franchises) / len(franchises)
avg_trust = sum(int(row["methodology_trust_score"]) for row in franchises) / len(franchises)
accuracy = sum(1 for row in classification_rows if row["actual_label"] == row["predicted_label"]) / len(classification_rows)
review_rate = sum(1 for row in classification_rows if row["needs_human_review"] == "Yes") / len(classification_rows)
top = roadmap[0]

summary = {
    "franchise_count": len(franchises),
    "annual_launches": sum(int(row["annual_launches"]) for row in franchises),
    "avg_data_readiness": pct(avg_readiness),
    "avg_methodology_trust": pct(avg_trust),
    "manual_hours_blocked": round(total_hours),
    "estimated_revenue_blocked": total_revenue_blocked,
    "classification_accuracy": pct(accuracy * 100),
    "review_rate": pct(review_rate * 100),
    "top_franchise": top["franchise_name"],
    "top_score": top["roadmap_score"],
    "best_package": package_readiness[0]["package_name"],
    "best_package_readiness": package_readiness[0]["readiness_score"],
}

app_payload = {
    "summary": summary,
    "roadmap": roadmap,
    "franchises": franchises,
    "methodologyQueue": methodology_queue,
    "packageReadiness": package_readiness[:18],
    "aiReviewQueue": ai_review_queue,
    "workflowEvents": workflow_events,
    "classification": classification_rows,
}

write_csv(
    DATA / "ranking_franchises.csv",
    franchises,
    [
        "franchise_id",
        "franchise_name",
        "vertical",
        "geography",
        "maturity",
        "sales_demand_score",
        "data_readiness_score",
        "methodology_trust_score",
        "methodology_complexity",
        "annual_launches",
        "workflow_cycle_days",
        "manual_research_hours",
        "licensed_data_requests_qtr",
        "data_rights_status",
        "next_release",
    ],
)
write_csv(
    DATA / "workflow_events.csv",
    workflow_events,
    [
        "event_id",
        "franchise_id",
        "week",
        "stage",
        "severity",
        "exception_type",
        "manual_hours_blocked",
        "estimated_revenue_blocked",
    ],
)
write_csv(
    DATA / "methodology_controls.csv",
    controls,
    [
        "franchise_id",
        "control_name",
        "control_group",
        "completeness_pct",
        "methodology_drift_score",
        "owner",
        "release_blocker",
    ],
)
write_csv(
    DATA / "commercial_packages.csv",
    packages,
    [
        "package_id",
        "franchise_id",
        "package_name",
        "commercial_motion",
        "buyer",
        "revenue_potential_score",
        "sales_fit_score",
        "implementation_effort_score",
        "readiness_score",
        "primary_gap",
    ],
)
write_csv(
    DATA / "ai_classification_eval.csv",
    classification_rows,
    [
        "case_id",
        "franchise_id",
        "input_type",
        "actual_label",
        "predicted_label",
        "confidence_pct",
        "needs_human_review",
        "failure_mode",
    ],
)
write_csv(
    OUTPUTS / "roadmap_priority.csv",
    roadmap,
    [
        "franchise_id",
        "franchise_name",
        "vertical",
        "maturity",
        "roadmap_score",
        "sales_demand_score",
        "data_readiness_score",
        "methodology_trust_score",
        "workflow_cycle_days",
        "manual_hours_blocked",
        "estimated_revenue_blocked",
        "release_blockers",
        "package_count",
        "best_package_readiness",
        "recommended_bet",
    ],
)
write_csv(
    OUTPUTS / "methodology_queue.csv",
    methodology_queue,
    [
        "franchise_id",
        "control_name",
        "control_group",
        "completeness_pct",
        "methodology_drift_score",
        "owner",
        "release_blocker",
        "fix_priority_score",
    ],
)
write_csv(
    OUTPUTS / "package_readiness.csv",
    package_readiness,
    [
        "package_id",
        "franchise_id",
        "package_name",
        "commercial_motion",
        "buyer",
        "revenue_potential_score",
        "sales_fit_score",
        "implementation_effort_score",
        "readiness_score",
        "primary_gap",
    ],
)
write_csv(
    OUTPUTS / "ai_review_queue.csv",
    ai_review_queue,
    [
        "case_id",
        "franchise_id",
        "input_type",
        "actual_label",
        "predicted_label",
        "confidence_pct",
        "needs_human_review",
        "failure_mode",
    ],
)
write_text(OUTPUTS / "app_payload.json", json.dumps(app_payload, indent=2))
write_text(OUTPUTS / "summary.json", json.dumps(summary, indent=2))

readme = """# Publisher Intelligence Rankings Platform Studio

Portfolio artifact for a Product Manager role focused on scaling a global business publisher's rankings intelligence platform. The project models how a PM can turn editorial rankings, research workflows, structured list data, AI-assisted classification, and commercial packaging into a roadmap that Engineering, Data, Research, Editorial, and Sales can execute together.

## Portfolio Surfaces

### Product Roadmap Command Center

![Product roadmap command center](docs/images/roadmap-command-center.png)

**Product roadmap command center:** Prioritizes ranking franchises by sales demand, data readiness, methodology trust, workflow friction, and commercial readiness. This is the executive PM view for deciding which platform bets to ship next.

### Data And Methodology Operations

![Data and methodology operations](docs/images/data-methodology-ops.png)

**Data and methodology operations:** Shows canonical schema gaps, release blockers, workflow bottlenecks, and AI classification review triggers. This is the Engineering and Data view for turning rankings from research artifacts into repeatable structured data products.

### Commercial Packaging Lab

![Commercial packaging lab](docs/images/commercial-packaging-lab.png)

**Commercial packaging lab:** Evaluates subscription, enterprise, licensing, and data-product offers by revenue potential, Sales fit, implementation effort, and platform readiness. This is the Sales partnership view for translating capabilities into scalable packages.

## What This Project Demonstrates

- Product roadmap ownership for a platform that supports rankings, vertical expansion, data quality, and commercial use cases.
- Structured data analysis across ranking franchises, methodology controls, workflow exceptions, and commercial package readiness.
- AI-driven feature judgment through classification confidence, human review thresholds, and failure mode tracking.
- Cross-functional execution planning for Product, Engineering, Data, Editorial, Research Ops, and Sales.
- KPI discipline across platform adoption, workflow efficiency, methodology trust, and revenue enablement.

## Data

The data is synthetic and documented. It does not represent real company performance.

Public research shows that global business publishers operate many recurring list and ranking franchises, maintain proprietary methodologies, license selected list data, and package audience or content capabilities for commercial partners. Actual platform telemetry, list workflow data, data licensing revenue, and AI classification performance are proprietary, so this project synthesizes a realistic operating dataset around that public structure.

Generated datasets:

- `data/ranking_franchises.csv`: 12 ranking franchises across wealth, entrepreneurship, creators, leadership, careers, education, sports business, AI and innovation, luxury, personal finance, healthcare business, and sustainability.
- `data/workflow_events.csv`: 144 modeled workflow exceptions across nomination intake, research validation, methodology scoring, editorial review, structured data publishing, and commercial packaging.
- `data/methodology_controls.csv`: 144 canonical schema and methodology control checks with completeness, drift, owner, and release blocker flags.
- `data/commercial_packages.csv`: 30 potential commercial offers across data licensing, enterprise subscriptions, vertical intelligence, verification workflows, sales enablement, and regional expansion.
- `data/ai_classification_eval.csv`: 180 AI-assisted classification test cases with labels, confidence, review routing, and failure modes.

Synthetic generation assumptions:

- Sales demand, data readiness, methodology trust, workflow cycle time, and manual research hours are seeded from normal distributions by franchise maturity.
- Workflow exceptions are weighted toward research validation and methodology scoring because those stages usually carry the heaviest data provenance and repeatability risk.
- Commercial readiness blends data readiness, methodology trust, Sales fit, revenue potential, and implementation effort.
- AI classification confidence is modeled with a beta distribution, then routed to human review when confidence falls below 72 percent or when predicted and actual labels disagree.

## Analysis Outputs

- `analysis/outputs/roadmap_priority.csv`: PM roadmap priority queue by franchise.
- `analysis/outputs/methodology_queue.csv`: Highest priority data and methodology fixes.
- `analysis/outputs/package_readiness.csv`: Commercial package readiness ranking.
- `analysis/outputs/ai_review_queue.csv`: Low-confidence or incorrect classification cases requiring human review.
- `analysis/outputs/app_payload.json`: Static application payload used by the web artifact.
- `analysis/executive_findings.md`: Interview-ready findings and recommended roadmap bets.
- `analysis/analysis_plan.md`: Product analysis plan and scoring logic.
- `analysis/sql_checks.sql`: SQL examples for validating platform KPIs and release blockers.

## Scope

This artifact does:

- Model the PM decisions needed to scale rankings into structured intelligence products.
- Show how roadmap priority connects to data readiness, methodology trust, workflow efficiency, and commercial packaging.
- Provide an interactive static web artifact with three distinct surfaces.

This artifact does not:

- Claim to use private company data.
- Recreate a production editorial workflow or commercial contract system.
- Replace legal, editorial, or rights review for licensed list products.

## Run Locally

```bash
python3 -m http.server 4174
```

Then open `http://localhost:4174`.
"""
write_text(ROOT / "README.md", readme)

data_readme = """# Data README

All datasets in this folder are synthetic, generated by `scripts/score_operating_data.py`, and designed to model a rankings intelligence platform for a global business publisher.

The data is shaped around public-domain operating patterns: recurring list franchises, editorial and research methodology gates, structured data publishing, data licensing requests, and commercial packaging. It does not represent real company performance.

Regenerate the data and analysis outputs with:

```bash
python3 scripts/score_operating_data.py
```
"""
write_text(DATA / "README.md", data_readme)

analysis_plan = f"""# Analysis Plan

## Goal

Prioritize platform investments that help a publisher scale rankings into structured intelligence products while protecting methodology trust and creating repeatable commercial packages.

## Scoring Logic

Roadmap score combines:

- Sales demand score, 22 percent.
- Data readiness score, 22 percent.
- Methodology trust score, 18 percent.
- Best package readiness, 16 percent.
- Workflow cycle efficiency, 10 percent.
- Estimated revenue blocked by workflow exceptions, 12 percent.

Commercial package readiness combines data readiness, methodology trust, Sales fit, revenue potential, and implementation effort.

AI classification cases route to human review when confidence is below 72 percent or predicted labels disagree with test labels.

## Current Portfolio Summary

- Ranking franchises modeled: {summary['franchise_count']}.
- Annual launches modeled: {summary['annual_launches']}.
- Average data readiness: {summary['avg_data_readiness']} percent.
- Average methodology trust: {summary['avg_methodology_trust']} percent.
- Classification accuracy: {summary['classification_accuracy']} percent.
- Human review rate: {summary['review_rate']} percent.
"""
write_text(ANALYSIS / "analysis_plan.md", analysis_plan)

executive_findings = f"""# Executive Findings

## What I Analyzed

I modeled {summary['franchise_count']} ranking franchises, {len(workflow_events)} workflow events, {len(controls)} methodology controls, {len(packages)} commercial packages, and {len(classification_rows)} AI classification test cases.

## Findings

- The top roadmap candidate is {summary['top_franchise']} with a roadmap score of {summary['top_score']}.
- The portfolio has {summary['manual_hours_blocked']:,} modeled manual hours blocked by workflow exceptions, with ${summary['estimated_revenue_blocked']:,} in estimated commercial work delayed by data or process friction.
- Average data readiness is {summary['avg_data_readiness']} percent and average methodology trust is {summary['avg_methodology_trust']} percent, which means scaling should focus on canonical schema coverage before adding many new verticals.
- AI classification accuracy is {summary['classification_accuracy']} percent with a {summary['review_rate']} percent human review rate, so the feature is useful for triage but should stay human-in-the-loop for launch decisions.
- The strongest commercial package candidate is {summary['best_package']} with readiness of {summary['best_package_readiness']}.

## Recommendation

Ship a two-quarter platform roadmap that first fixes release-blocking schema and methodology controls, then packages the highest-readiness franchises into licensed data and enterprise subscription offers. Treat AI classification as an assistant layer for nomination intake and entity matching, with explicit confidence thresholds and reviewer queues.
"""
write_text(ANALYSIS / "executive_findings.md", executive_findings)

data_dictionary = """# Data Dictionary

| File | Grain | Purpose |
| --- | --- | --- |
| `data/ranking_franchises.csv` | Ranking franchise | Product portfolio inputs for maturity, demand, readiness, trust, cycle time, and data rights status. |
| `data/workflow_events.csv` | Workflow exception | Operating events that block research, editorial, data publishing, or commercial packaging. |
| `data/methodology_controls.csv` | Franchise control | Canonical schema and methodology checks used to identify release blockers. |
| `data/commercial_packages.csv` | Commercial offer | Potential subscription, enterprise, licensing, and data-product packages. |
| `data/ai_classification_eval.csv` | Classification test case | AI-assisted labeling outcomes with confidence and human review routing. |
| `analysis/outputs/roadmap_priority.csv` | Ranking franchise | Product roadmap priority queue. |
| `analysis/outputs/methodology_queue.csv` | Control blocker | Highest priority data and methodology fixes. |
| `analysis/outputs/package_readiness.csv` | Commercial offer | Sales and packaging readiness queue. |
| `analysis/outputs/ai_review_queue.csv` | Classification test case | Low-confidence or incorrect AI cases requiring human review. |
| `analysis/outputs/app_payload.json` | Static app payload | Combined data consumed by the web artifact. |
"""
write_text(ROOT / "data_dictionary.md", data_dictionary)

sql = """-- SQL checks for a publisher rankings intelligence platform artifact.

-- 1. Roadmap queue by commercial and platform readiness.
select
  franchise_id,
  franchise_name,
  vertical,
  roadmap_score,
  recommended_bet
from roadmap_priority
order by roadmap_score desc;

-- 2. Release blockers by owner.
select
  owner,
  count(*) as blocker_count,
  avg(completeness_pct) as avg_completeness,
  avg(methodology_drift_score) as avg_methodology_drift
from methodology_controls
where release_blocker = 'Yes'
group by owner
order by blocker_count desc;

-- 3. Human review load for AI classification.
select
  failure_mode,
  count(*) as cases,
  avg(confidence_pct) as avg_confidence
from ai_classification_eval
where needs_human_review = 'Yes'
group by failure_mode
order by cases desc;

-- 4. Commercial packages ready for Sales enablement.
select
  package_name,
  commercial_motion,
  buyer,
  readiness_score,
  primary_gap
from commercial_packages
where readiness_score >= 75
order by readiness_score desc;
"""
write_text(ANALYSIS / "sql_checks.sql", sql)

status = """# Status

- Status: upgraded through the Portfolio Artifact Upgrade Workflow.
- Artifact type: Product strategy and PRD-style platform studio.
- Surfaces: roadmap command center, data and methodology operations, commercial packaging lab.
- Data: synthetic, generated and documented.
- Last updated: 2026-05-31.
"""
write_text(ROOT / "STATUS.md", status)

package = """{
  "scripts": {
    "start": "python3 -m http.server 4174",
    "analyze": "python3 scripts/score_operating_data.py"
  }
}
"""
write_text(ROOT / "package.json", package)

index = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Publisher Intelligence Rankings Platform Studio</title>
  <link rel="stylesheet" href="src/styles.css">
</head>
<body>
  <main class="app-shell">
    <header class="hero">
      <div>
        <p class="eyebrow">Product strategy artifact</p>
        <h1>Publisher Intelligence Rankings Platform Studio</h1>
        <p class="hero-copy">A PM workbench for scaling rankings into structured intelligence products, trusted methodology operations, and revenue-ready commercial packages.</p>
      </div>
      <section class="hero-panel" aria-label="Portfolio summary">
        <dl id="summaryGrid"></dl>
      </section>
    </header>

    <nav class="tabs" aria-label="Artifact surfaces">
      <button class="tab active" type="button" data-view="roadmap">Roadmap</button>
      <button class="tab" type="button" data-view="ops">Data Ops</button>
      <button class="tab" type="button" data-view="commercial">Commercial</button>
    </nav>

    <section class="surface active" id="roadmapSurface" aria-label="Product roadmap command center">
      <div class="section-heading">
        <div>
          <p class="eyebrow">Surface 01</p>
          <h2>Product Roadmap Command Center</h2>
        </div>
        <p>Prioritize platform bets by demand, readiness, trust, workflow friction, and package potential.</p>
      </div>
      <div class="roadmap-layout">
        <section class="queue-panel">
          <h3>Roadmap priority queue</h3>
          <div id="roadmapQueue"></div>
        </section>
        <section class="decision-panel">
          <h3>PM decision brief</h3>
          <div id="decisionBrief"></div>
        </section>
      </div>
    </section>

    <section class="surface" id="opsSurface" aria-label="Data and methodology operations">
      <div class="section-heading">
        <div>
          <p class="eyebrow">Surface 02</p>
          <h2>Data And Methodology Operations</h2>
        </div>
        <p>Translate research workflows into canonical data, methodology controls, and human-in-the-loop AI review.</p>
      </div>
      <div class="ops-grid">
        <section>
          <h3>Release blockers</h3>
          <div id="methodologyQueue"></div>
        </section>
        <section>
          <h3>AI review queue</h3>
          <div id="aiReviewQueue"></div>
        </section>
        <section class="wide">
          <h3>Workflow bottlenecks</h3>
          <div id="workflowBottlenecks"></div>
        </section>
      </div>
    </section>

    <section class="surface" id="commercialSurface" aria-label="Commercial packaging lab">
      <div class="section-heading">
        <div>
          <p class="eyebrow">Surface 03</p>
          <h2>Commercial Packaging Lab</h2>
        </div>
        <p>Turn platform capabilities into subscription, enterprise, licensing, and data-product offers Sales can package.</p>
      </div>
      <div class="package-grid" id="packageGrid"></div>
    </section>
  </main>
  <script src="src/app.js" type="module"></script>
</body>
</html>
"""
write_text(ROOT / "index.html", index)

app_js = """const currency = new Intl.NumberFormat("en-US", {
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
"""
write_text(SRC / "app.js", app_js)

css = """:root {
  color-scheme: light;
  --ink: #17201b;
  --muted: #66736d;
  --line: #d9ded8;
  --paper: #fbfcf8;
  --panel: #ffffff;
  --teal: #0f766e;
  --green: #2f7d32;
  --amber: #b7791f;
  --red: #b42318;
  --blue: #1f5f99;
}

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

.app-shell {
  width: min(1180px, calc(100% - 32px));
  margin: 0 auto;
  padding: 28px 0 44px;
}

.hero {
  min-height: 420px;
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(320px, .85fr);
  gap: 24px;
  align-items: stretch;
  padding: 30px;
  background: #18231f;
  color: #f8fbf2;
  border: 1px solid #24352e;
}

.hero > div:first-child {
  align-self: end;
}

.eyebrow {
  margin: 0 0 10px;
  color: #d6b25e;
  font-size: 12px;
  font-weight: 800;
  letter-spacing: .08em;
  text-transform: uppercase;
}

h1,
h2,
h3,
h4,
p {
  margin-top: 0;
}

h1 {
  max-width: 800px;
  margin-bottom: 18px;
  font-size: clamp(44px, 7vw, 78px);
  line-height: .92;
  letter-spacing: 0;
}

.hero-copy {
  max-width: 780px;
  margin-bottom: 0;
  color: #dce5da;
  font-size: 20px;
  line-height: 1.45;
}

.hero-panel {
  align-self: stretch;
  display: flex;
  align-items: stretch;
  padding: 18px;
  background: #f8fbf2;
  color: var(--ink);
  border: 1px solid #e2e7dd;
}

#summaryGrid {
  width: 100%;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  margin: 0;
}

#summaryGrid div,
.brief-grid div {
  min-width: 0;
  padding: 16px;
  background: #ffffff;
  border: 1px solid var(--line);
}

dt {
  color: var(--muted);
  font-size: 12px;
  font-weight: 800;
  text-transform: uppercase;
}

dd {
  margin: 6px 0 4px;
  font-size: 28px;
  font-weight: 850;
}

#summaryGrid span,
.brief-grid span,
.package-head span,
.bar-row span,
.package-card footer {
  color: var(--muted);
  font-size: 13px;
  line-height: 1.35;
}

.tabs {
  position: sticky;
  top: 0;
  z-index: 2;
  display: flex;
  gap: 8px;
  padding: 14px 0;
  background: var(--paper);
  border-bottom: 1px solid var(--line);
}

.tab {
  min-height: 44px;
  padding: 0 18px;
  background: #fff;
  border: 1px solid var(--line);
  color: var(--ink);
  font-weight: 800;
  cursor: pointer;
}

.tab.active {
  background: var(--ink);
  color: #fff;
  border-color: var(--ink);
}

.surface {
  display: none;
  padding-top: 28px;
}

.surface.active {
  display: block;
}

.section-heading {
  display: flex;
  justify-content: space-between;
  gap: 24px;
  align-items: end;
  margin-bottom: 18px;
}

.section-heading h2 {
  margin-bottom: 0;
  font-size: 34px;
  letter-spacing: 0;
}

.section-heading > p {
  max-width: 470px;
  margin-bottom: 0;
  color: var(--muted);
  line-height: 1.55;
}

.roadmap-layout,
.ops-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(340px, .85fr);
  gap: 18px;
}

.queue-panel,
.decision-panel,
.ops-grid section {
  min-width: 0;
  background: #fff;
  border: 1px solid var(--line);
  padding: 20px;
}

.queue-panel h3,
.decision-panel h3,
.ops-grid h3 {
  margin-bottom: 16px;
}

.queue-row,
.control-row {
  display: grid;
  grid-template-columns: 42px minmax(0, 1fr) auto;
  gap: 14px;
  align-items: center;
  min-height: 76px;
  padding: 14px 0;
  border-top: 1px solid var(--line);
}

.control-row {
  grid-template-columns: minmax(0, 1fr) auto;
}

.rank {
  width: 36px;
  height: 36px;
  display: grid;
  place-items: center;
  background: #e7f1ef;
  color: var(--teal);
  font-weight: 900;
}

.queue-row h4,
.control-row h4 {
  margin-bottom: 4px;
  font-size: 16px;
}

.queue-row p,
.control-row p,
.package-card p,
.brief-callout p {
  margin-bottom: 0;
  color: var(--muted);
  line-height: 1.45;
}

.score,
.control-row > span,
.package-head strong {
  min-width: 54px;
  padding: 8px 10px;
  text-align: center;
  color: #fff;
  font-weight: 900;
}

.strong {
  background: var(--green);
}

.watch {
  background: var(--amber);
}

.risk {
  background: var(--red);
}

.brief-callout {
  padding: 22px;
  background: #f6f2e8;
  border: 1px solid #e4d8bc;
}

.brief-callout span {
  display: block;
  margin-bottom: 8px;
  color: var(--amber);
  font-size: 12px;
  font-weight: 900;
  text-transform: uppercase;
}

.brief-callout strong {
  display: block;
  margin-bottom: 10px;
  font-size: 28px;
  line-height: 1.05;
}

.brief-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
  margin-top: 14px;
}

.brief-grid strong {
  display: block;
  margin-top: 6px;
  font-size: 24px;
}

.ops-grid {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}

.ops-grid .wide {
  grid-column: 1 / -1;
}

.bar-row {
  display: grid;
  grid-template-columns: 260px minmax(0, 1fr);
  gap: 18px;
  align-items: center;
  padding: 14px 0;
  border-top: 1px solid var(--line);
}

.bar-row strong,
.bar-row span {
  display: block;
}

.bar-track {
  height: 18px;
  background: #e8ece6;
  overflow: hidden;
}

.bar-track span {
  display: block;
  height: 100%;
  background: var(--blue);
}

.package-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
}

.package-card {
  min-height: 260px;
  display: flex;
  flex-direction: column;
  padding: 18px;
  background: #fff;
  border: 1px solid var(--line);
}

.package-head {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  align-items: start;
  margin-bottom: 18px;
}

.package-card h3 {
  margin-bottom: 8px;
  font-size: 21px;
  line-height: 1.15;
}

.package-card dl {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 8px;
  margin: auto 0 14px;
}

.package-card dl div {
  padding: 10px;
  background: #f5f7f2;
}

.package-card dd {
  font-size: 22px;
}

@media (max-width: 900px) {
  .hero,
  .roadmap-layout,
  .ops-grid,
  .package-grid,
  .section-heading {
    grid-template-columns: 1fr;
  }

  .section-heading {
    display: grid;
  }

  .bar-row {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 620px) {
  .app-shell {
    width: min(100% - 22px, 1180px);
  }

  .hero {
    padding: 20px;
  }

  #summaryGrid,
  .brief-grid,
  .package-card dl {
    grid-template-columns: 1fr;
  }

  .tabs {
    overflow-x: auto;
  }

  .tab {
    white-space: nowrap;
  }
}
"""
write_text(SRC / "styles.css", css)

print("Generated publisher intelligence rankings platform artifact.")
print(f"Top roadmap candidate: {summary['top_franchise']} ({summary['top_score']})")
print(f"AI classification accuracy: {summary['classification_accuracy']}%")
print(f"Estimated revenue blocked: ${summary['estimated_revenue_blocked']:,}")
