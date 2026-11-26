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

result = collection.query(
    query_texts=[
        "removable devices"
    ],
    n_results=2,
)

print(result)