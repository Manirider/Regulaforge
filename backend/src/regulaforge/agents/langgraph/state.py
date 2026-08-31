from __future__ import annotations

import time
from typing import Any, TypedDict

from regulaforge.agents.domain.enums import AgentRole, RoutingDecision
from regulaforge.agents.domain.models import AgentState, Task


class AgentWorkflowState(TypedDict, total=False):
    task: Task
    supervisor_state: AgentState | None
    monitoring_state: AgentState | None
    knowledge_graph_state: AgentState | None
    risk_prediction_state: AgentState | None
    clause_drafting_state: AgentState | None
    legal_state: AgentState | None
    audit_state: AgentState | None
    notification_state: AgentState | None
    human_approval_state: AgentState | None
    routing_decision: RoutingDecision | None
    current_agent: AgentRole | None
    errors: list[str]
    start_time: float
    agent_results: dict[str, Any]
    elapsed_seconds: float


def create_initial_state(task: Task) -> AgentWorkflowState:
    return AgentWorkflowState(
        task=task,
        supervisor_state=None,
        monitoring_state=None,
        knowledge_graph_state=None,
        risk_prediction_state=None,
        clause_drafting_state=None,
        legal_state=None,
        audit_state=None,
        notification_state=None,
        human_approval_state=None,
        routing_decision=None,
        current_agent=None,
        errors=[],
        start_time=time.time(),
        agent_results={},
        elapsed_seconds=0.0,
    )
