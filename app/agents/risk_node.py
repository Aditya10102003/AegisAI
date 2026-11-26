from app.agents.services import (
    get_risk_context
)


def risk_node(
    state,
):

    risk = get_risk_context(
        state["employee_id"]
    )

    state[
        "risk_data"
    ] = (
        f"""
Risk Score:
{risk['risk_score']}

Risk Level:
{risk['risk_level']}

Incident Count:
{risk['incident_count']}
"""
    )

    return state