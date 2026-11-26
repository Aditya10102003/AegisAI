import requests


from app.services.vector_store import (
    collection
)
def answer_question(
    employee_id: str,
    question: str,
    incidents: list[str],
    risk_level: str,
    recommendation: str,
):
    result = collection.query(
        query_texts=[question],
        n_results=3,
    )

    retrieved_docs = (
        result["documents"][0]
        if result["documents"]
        else []
    )

    context = "\n\n".join(
        retrieved_docs
    )

    prompt = f"""
You are an information security
governance assistant.

Employee:
{employee_id}

Risk Level:
{risk_level}

Current Recommendation:
{recommendation}

Security Incidents:
{incidents}

Relevant Policy Content:
{context}

Question:
{question}

Answer the question using the
retrieved policy content.

If a policy supports the answer,
reference that policy.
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

    return response.json()[
        "response"
    ]