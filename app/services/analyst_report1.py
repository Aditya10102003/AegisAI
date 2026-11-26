import requests


def generate_analyst_report(
    employee_name,
    risk_score,
    risk_level,
    groups,
    resources,
    incidents,
    revocations,
):

    prompt = f"""
You are a senior banking
identity governance analyst.

The following employee is being assessed.

This employee is being assessed.

Employee Name:
{employee_name}

Do not invent job titles, seniority,
department names, or responsibilities.
Use only information provided below.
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

Provide:

Executive Summary

Risks

Recommendation

Maximum 300 words.

"""
    
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5-coder:1.5b",
            "prompt": prompt,
            "stream": False,
        },
        timeout=900,
    )

    return response.json()["response"]