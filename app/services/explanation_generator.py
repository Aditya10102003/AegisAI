def generate_risk_explanation(
    employee_id: str,
    risk_level: str,
    incidents: list[str],
    recommendation: str,
    policies: list,
):
    explanation = []

    explanation.append(
        f"Employee {employee_id} has been classified as {risk_level} risk."
    )

    explanation.append(
        "The employee has accumulated multiple information security incidents."
    )

    for policy in policies:

        explanation.append(
            f"\nRelevant Policy: {policy['policy_name']}"
        )

        excerpt = "\n".join(
            policy["excerpt"]
        )

        explanation.append(excerpt)

    explanation.append(
        f"\nRecommendation: {recommendation}."
    )

    return "\n\n".join(explanation)