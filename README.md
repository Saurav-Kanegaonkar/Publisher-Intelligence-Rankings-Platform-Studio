# Publisher Intelligence Rankings Platform Studio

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
