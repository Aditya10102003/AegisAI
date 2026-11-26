import requests


def evaluate_extension(
    employee_name,
    group_name,
    risk_level,
    last_used,
    access_count,
    reason,
):
    prompt = f"""
You are a banking access governance analyst.

Employee:
{employee_name}

Group:
{group_name}

Risk Level:
{risk_level}

Last Used:
{last_used}

Usage Count:
{access_count}

Business Reason:
{reason}

Should access be extended?

Provide:

1. Risk Level
2. Recommendation
3. Justification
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