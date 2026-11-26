from fastapi import APIRouter

from app.services.policy_repository import (
    load_policy,
    list_policies,
)

router = APIRouter()

@router.get("/policies")
def get_policies():

    return {
        "policies": list_policies()
    }

@router.get("/policies/{policy_name}")
def get_policy(
    policy_name: str
):

    content = load_policy(
        policy_name
    )

    if not content:
        return {
            "error": "Policy not found"
        }

    return {
        "policy": policy_name,
        "content": content,
    }