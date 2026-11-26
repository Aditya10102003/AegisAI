import requests
def answer_node(
    state,
):

    prompt = f"""
You are a banking governance analyst.

Question:
{state["question"]}

Risk Context:
{state["risk_data"]}

Policy Context:
{state["policy_data"]}

Revocation Context:
{state["revocation_data"]}

Provide:

1. Risk Assessment

2. Key Concerns

3. Governance Recommendation

Use professional language.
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
    state[
        "final_answer"
    ] = response.json()[
        "response"
    ]

    return state
