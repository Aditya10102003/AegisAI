from fastapi import APIRouter

from app.agents.graph import (
    graph
)

router = APIRouter()
@router.get(
    "/langgraph-test"
)
def run_graph(
    question: str,
):

    result = graph.invoke(
        {
            "employee_id":
                "EMP001",

            "question":
                question,
        }
    )
    return result