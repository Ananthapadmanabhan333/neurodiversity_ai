def generate_support_plan(risk, behaviour):
    if risk["risk_level"] == "Low":
        return [
            "Continue regular play-based learning",
            "Encourage storytelling and interaction",
            "Observe behaviour monthly"
        ]

    if risk["risk_level"] == "Moderate":
        return [
            "Play turn-taking games daily",
            "Encourage eye contact gently during play",
            "Limit screen time and increase interactive tasks",
            "Track attention span weekly"
        ]

    return [
        "Increase structured play sessions",
        "Use visual cues and routines",
        "Encourage communication through gestures and pictures",
        "Consider consulting a child development professional"
    ]