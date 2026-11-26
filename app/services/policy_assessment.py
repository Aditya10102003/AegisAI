def generate_policy_assessment(
    report,
    policies,
):
    assessment = []

    assessment.append(
        report["executive_summary"]
    )

    assessment.append("")

    assessment.append(
        "Policy Assessment:"
    )

    for policy in policies:

        assessment.append(
            f"- {policy['policy_name']}"
        )

        assessment.extend(
            policy["excerpt"]
        )

        assessment.append("")

    assessment.append(
        f"Final Recommendation: "
        f"{report['recommendation']}"
    )

    return "\n".join(assessment)