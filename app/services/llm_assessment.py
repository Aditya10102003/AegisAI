import requests


def generate_llm_assessment(
    employee_id,
    risk_score,
    risk_level,
    incidents,
    policies,
):
    prompt = f"""
You are a senior banking information security analyst.

Employee ID:
{employee_id}

Risk Score:
{risk_score}

Risk Level:
{risk_level}

Security Incidents:
{chr(10).join(f"- {i}" for i in incidents)}

Relevant Policies:

{policies}

Generate:

1. Executive Summary
2. Risk Analysis
3. Policy Violations
4. Final Recommendation

Keep the response professional.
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