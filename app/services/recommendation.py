def generate_recommendation(
    risk_score: int,
    risk_level: str,
):
    if risk_score >= 80:
        return {
            "recommendation": "DENY",
            "reason": (
                "Employee has a very high "
                "behavioral risk score."
            ),
        }

    if risk_level == "HIGH":
        return {
            "recommendation": "MANUAL_REVIEW",
            "reason": (
                "Employee has repeated "
                "security violations."
            ),
        }

    if risk_level == "MEDIUM":
        return {
            "recommendation": "ADDITIONAL_APPROVAL",
            "reason": (
                "Employee risk requires "
                "manager review."
            ),
        }

    return {
        "recommendation": "APPROVE",
        "reason": (
            "Behavioral risk is low."
        ),
    }