from typing import TypedDict


class GovernanceState(
    TypedDict
):
    employee_id: str

    question: str

    risk_data: str

    policy_data: str

    revocation_data: str

    final_answer: str