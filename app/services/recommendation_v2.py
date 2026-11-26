def generate_advanced_recommendation(
    risk_score: int,
    incident_count: int,
    department: str,
    action: str,
    resource_sensitivity: str,
):
    reasons = []

    recommendation = "APPROVE"

    if risk_score >= 80:
        recommendation = "DENY"
        reasons.append(
            "Employee risk score exceeds acceptable threshold."
        )

    elif risk_score >= 50:
        recommendation = "MANUAL_REVIEW"
        reasons.append(
            "Employee has elevated behavioral risk."
        )

    if incident_count >= 3:
        reasons.append(
            "Employee has repeated information security violations."
        )

    if resource_sensitivity in [
        "CRITICAL",
        "RESTRICTED",
    ]:
        reasons.append(
            "Requested resource contains sensitive information."
        )

    if action in [
        "APPROVE_PAYMENT",
        "ADMIN",
        "APPROVE_USER",
    ]:
        reasons.append(
            "Requested action is highly privileged."
        )

    return {
        "recommendation": recommendation,
        "reasoning": reasons,
    }
