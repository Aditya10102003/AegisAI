import requests


def evaluate_access_request(
    employee_name,
    current_groups,
    requested_group,
    risk_level,
    incidents,
    revocations,
):

    prompt = f"""
You are an Identity Governance analyst.

Employee:
{employee_name}

Current Groups:
{current_groups}

Requested Group:
{requested_group}

Risk Level:
{risk_level}

Security Incidents:
{incidents}

Previous Revocations:
{revocations}

Determine:

1. Risk Level
2. Recommendation
3. Justification

Respond as a professional banking
identity governance analyst.
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.1",
            "prompt": prompt,
            "stream": False,
        },
        timeout=300,
    )

    return response.json()["response"]