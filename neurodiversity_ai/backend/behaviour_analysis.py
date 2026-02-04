def analyze_behaviour(features):
    eye = features["eye_contact_ratio"]
    move = features["movement_ratio"]

    behaviour = {}

    behaviour["eye_contact"] = (
        "good" if eye > 0.7 else
        "moderate" if eye > 0.4 else
        "low"
    )

    behaviour["activity_level"] = (
        "active" if move > 0.7 else
        "moderate" if move > 0.4 else
        "low"
    )

    return behaviour