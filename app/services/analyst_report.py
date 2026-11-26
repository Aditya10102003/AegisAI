def generate_rule_based_report(
    employee_id: str,
    risk_score: int,
    risk_level: str,
    incidents: list[str],
    recommendation: str,
):
    findings = []

    usb_count = incidents.count(
        "UNAUTHORIZED_USB"
    )

    email_count = incidents.count(
        "EMAIL_FORWARD"
    )

    drive_count = incidents.count(
        "GOOGLE_DRIVE_SHARE"
    )

    proxy_count = incidents.count(
        "PROXY_VIOLATION"
    )

    if usb_count:
        findings.append(
            f"{usb_count} unauthorized USB device incidents detected."
        )

    if email_count:
        findings.append(
            f"{email_count} email forwarding incidents detected."
        )

    if drive_count:
        findings.append(
            f"{drive_count} external Google Drive sharing incidents detected."
        )

    if proxy_count:
        findings.append(
            f"{proxy_count} proxy policy violations detected."
        )

    executive_summary = (
        f"Employee {employee_id} has a risk score of "
        f"{risk_score} and is classified as {risk_level} risk. "
        f"The employee has demonstrated repeated information "
        f"security policy violations that require review."
    )

    return {
        "employee": employee_id,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "recommendation": recommendation,
        "executive_summary": executive_summary,
        "findings": findings,
    }

import requests
def generate_llm_analyst_report(
    employee_name,
    risk_score,
    risk_level,
    groups,
    resources,
    incidents,
    revocations,
):
    prompt = f"""
You are a senior banking identity
governance analyst.

Employee:
{employee_name}

Risk Score:
{risk_score}

Risk Level:
{risk_level}

Groups:
{groups}

Resources:
{resources}

Incidents:
{incidents}

Revocations:
{revocations}

Produce:

1. Executive Summary

2. Key Findings

3. Risks

4. Recommendation
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5-coder:1.5b",
            "prompt": prompt,
            "stream": False,
        },
        timeout=120,
    )

    return response.json()["response"]