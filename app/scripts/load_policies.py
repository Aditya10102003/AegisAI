import os
import sys

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            ".."
        )
    )
)

from app.services.vector_store import (
    collection,
)
policy_dir = "data/policies"

for file_name in os.listdir(
    policy_dir
):

    path = os.path.join(
        policy_dir,
        file_name,
    )

    with open(
        path,
        "r",
        encoding="utf-8",
    ) as f:

        content = f.read()

    collection.add(
        documents=[content],
        ids=[file_name],
    )

print(
    "✅ Policies loaded"
)