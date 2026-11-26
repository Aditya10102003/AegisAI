from app.agents.services import (
    get_revocation_context,
)


def revocation_node(
    state,
):

    revocations = (
        get_revocation_context(
            state["employee_id"]
        )
    )

    if not revocations:

        state[
            "revocation_data"
        ] = "No revocation history"

        return state

    lines = []

    for revocation in revocations:

        lines.append(
            f"""
Group:
{revocation['group']}

Reason:
{revocation['reason']}
"""
        )

    state[
        "revocation_data"
    ] = "\n".join(lines)

    return state