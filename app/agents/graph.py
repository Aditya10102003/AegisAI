from langgraph.graph import (
    StateGraph,
    END,
)

from app.agents.state import (
    GovernanceState,
)

from app.agents.risk_node import (
    risk_node,
)

from app.agents.policy_node import (
    policy_node,
)

from app.agents.answer_node import (
    answer_node,
)

from app.agents.revocation_node import (
    revocation_node
)

workflow = StateGraph(
    GovernanceState
)

workflow.add_node(
    "risk_node",
    risk_node
)

workflow.add_node(
    "policy_node",
    policy_node
)

workflow.add_node(
    "revocation_node",
    revocation_node
)

workflow.add_node(
    "answer_node",
    answer_node
)
workflow.set_entry_point(
    "risk_node"
)


workflow.add_edge(
    "risk_node",
    "policy_node"
)

workflow.add_edge(
    "policy_node",
    "revocation_node"
)

workflow.add_edge(
    "revocation_node",
    "answer_node"
)

workflow.add_edge(
    "answer_node",
    END
)
graph = workflow.compile()