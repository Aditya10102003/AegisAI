def get_incident_score(
    incident_type: str,
    severity: str,
) -> int:

    severity_score = {
        "LOW": 5,
        "MEDIUM": 15,
        "HIGH": 30,
        "CRITICAL": 50,
    }

    score = severity_score.get(
        severity.upper(),
        0,
    )

    return score