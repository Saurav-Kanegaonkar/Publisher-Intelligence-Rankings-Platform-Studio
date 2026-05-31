-- SQL checks for a publisher rankings intelligence platform artifact.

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
