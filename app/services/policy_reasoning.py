from app.services.policy_repository import (
    load_policy,
)


def get_relevant_policies(
    incident_types: list[str],
):
    policies = []

    mapping = {
        "UNAUTHORIZED_USB": "usb_policy",
        "EMAIL_FORWARD": "email_policy",
        "GOOGLE_DRIVE_SHARE": "google_drive_policy",
        "PROXY_VIOLATION": "proxy_policy",
    }

    for incident in set(incident_types):

        policy_name = mapping.get(
            incident
        )

        if policy_name:
            policy_content = load_policy(
                policy_name
            )

            policies.append(
                {
                    "policy_name": policy_name,
                    "content": policy_content,
                    "excerpt": policy_content.split("\n")[0:4],
                }
            )

    return policies