import requests


def ask_security_copilot(
    employee_id,
    risk_score,
    risk_level,
    incidents,
    policies,
    question,
):
    prompt = f"""
You are AegisAI Security Copilot.

Answer the user's question using the
employee risk profile, incidents,
and policies.

Employee:
{employee_id}

Risk Score:
{risk_score}

Risk Level:
{risk_level}

Incidents:
{chr(10).join(f"- {i}" for i in incidents)}

Policies:
{policies}

Question:
{question}

Provide a professional banking
information-security response.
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