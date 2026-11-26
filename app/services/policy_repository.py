from pathlib import Path

BASE_PATH = Path("knowledge_base")


def load_policy(policy_name: str):

    policy_file = BASE_PATH / f"{policy_name}.txt"

    if not policy_file.exists():
        return None

    return policy_file.read_text(
        encoding="utf-8"
    )


def list_policies():

    return [
        file.stem
        for file in BASE_PATH.glob("*.txt")
    ]