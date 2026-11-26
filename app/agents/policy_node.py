from app.services.vector_store import (
    collection
)
def policy_node(
    state,
):
    result = collection.query(
        query_texts=[
            state["question"]
        ],
        n_results=2,
    )
    docs = (
        result["documents"][0]
        if result["documents"]
        else []
    )

    snippets = []

    for doc in docs:

        snippets.append(
            doc[:250]
        )
    state[
        "policy_data"
    ] = "\n\n".join(
        snippets
    )

    return state