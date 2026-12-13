"""StudentPulse Agent deterministic aggregate-and-briefing vertical slice."""
from statistics import mean


def aggregate_attendance(rows, allowed_cohorts, requested_cohort):
    """Return aggregate facts only; never return student-level rows."""
    if requested_cohort not in set(allowed_cohorts):
        raise PermissionError("cohort access denied")
    selected = [r for r in rows if r.get("cohort") == requested_cohort]
    values = [float(r["attendance_pct"]) for r in selected
              if r.get("attendance_pct") is not None]
    if not values:
        return {
            "cohort": requested_cohort,
            "count": 0,
            "mean_attendance_pct": None,
            "source_id": f"AGG-{requested_cohort}-EMPTY",
        }
    return {
        "cohort": requested_cohort,
        "count": len(values),
        "mean_attendance_pct": round(mean(values), 2),
        "source_id": f"AGG-{requested_cohort}-ATTENDANCE-V1",
    }


def prepare_advisor_brief(aggregate, evidence):
    """Prepare a sourced draft; no student decision or outbound action."""
    observations = []
    if aggregate["mean_attendance_pct"] is not None:
        observations.append({
            "statement": (
                f"Mean attendance in the authorized cohort is "
                f"{aggregate['mean_attendance_pct']}%."
            ),
            "source_ids": [aggregate["source_id"]],
            "kind": "aggregate_observation",
        })
    for item in evidence:
        if not item.get("source_id") or not item.get("approved_for_use"):
            continue
        observations.append({
            "statement": item["excerpt"],
            "source_ids": [item["source_id"]],
            "kind": "document_evidence",
        })
    return {
        "cohort": aggregate["cohort"],
        "observations": observations,
        "unknowns": ["These observations do not establish causation or an individual outcome."],
        "suggested_questions": ["What contextual information should the advisor verify?"],
        "decision": None,
        "human_review_required": True,
    }
