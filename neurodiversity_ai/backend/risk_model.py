from typing import Dict, Any

# Simple rule-based risk estimator with input validation and safe defaults
# Replace with ML model (joblib) when available

def predict_risk(behaviour: Dict[str, Any]) -> Dict[str, Any]:
    """Estimate risk level from a behaviour summary dict.

    Expected keys in `behaviour`:
      - 'eye_contact': 'good'|'moderate'|'low'
      - 'activity_level': 'active'|'moderate'|'low'

    This function is defensive: missing or unexpected values are handled
    with sensible defaults so the API won't crash on KeyError.
    """

    if not isinstance(behaviour, dict):
        raise TypeError("`behaviour` must be a dict with expected keys")

    # scoring maps (lower is better)
    eye_scores = {"good": 0.0, "moderate": 0.2, "low": 0.4}
    activity_scores = {"active": 0.0, "moderate": 0.2, "low": 0.3}

    eye_val = behaviour.get("eye_contact")
    activity_val = behaviour.get("activity_level")

    # fallback to moderate if missing or unexpected
    eye_score = eye_scores.get(str(eye_val).lower(), 0.2)
    activity_score = activity_scores.get(str(activity_val).lower(), 0.2)

    score = eye_score + activity_score
    score = min(max(score, 0.0), 1.0)  # clamp

    if score < 0.3:
        level = "Low"
    elif score < 0.6:
        level = "Moderate"
    else:
        level = "High"

    return {
        "risk_level": level,
        "confidence_score": round(score, 2),
        "note": "This is an early behavioural screening, not a diagnosis."
    }