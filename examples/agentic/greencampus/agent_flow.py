"""GreenCampus EnergyOps deterministic anomaly-investigation vertical slice."""
from statistics import mean, pstdev


def detect_high_consumption(readings, asset_id, threshold_sigma=2.0):
    """Compare the latest reading to the preceding baseline for this asset."""
    series = [float(r["value"]) for r in readings if r["asset_id"] == asset_id]
    if len(series) < 4:
        raise ValueError("at least four readings are required")
    baseline, current = series[:-1], series[-1]
    center = mean(baseline)
    spread = pstdev(baseline)
    threshold = center + threshold_sigma * spread
    return {
        "asset_id": asset_id,
        "current_value": current,
        "baseline_mean": round(center, 3),
        "threshold": round(threshold, 3),
        "is_anomaly_candidate": current > threshold,
        "method": "mean_plus_sigma",
        "evidence_count": len(series),
        "causal_claim": None,
    }


def prepare_operator_action(anomaly_result, source_ids):
    """Create a recommendation only. No actuator or physical control is called."""
    if not anomaly_result["is_anomaly_candidate"]:
        return {"status": "NO_ACTION", "proposal": None}
    if not source_ids:
        raise ValueError("evidence source identifiers are required")
    return {
        "status": "PROPOSAL_READY",
        "proposal": {
            "asset_id": anomaly_result["asset_id"],
            "action": "inspect",
            "rationale_source_ids": list(source_ids),
            "expected_effect": "Operator investigates the elevated reading.",
            "uncertainty": "An anomaly candidate does not establish a physical cause.",
            "requires_human_approval": True,
        },
    }
