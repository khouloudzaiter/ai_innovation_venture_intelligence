from typing import Optional, TypedDict

from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import END, StateGraph

from app.agents.mock import mock_analysis
from app.agents.prompts import OPPORTUNITY_SYSTEM_PROMPT, OPPORTUNITY_USER_TEMPLATE
from app.agents.schemas import (
    EvaluationScore,
    OpportunityAnalysis,
    OpportunityResult,
)
from app.agents.scoring import compute_evaluation
from app.services.llm import get_llm_service


class OpportunityState(TypedDict):
    idea: str
    context: Optional[str]
    analysis: Optional[OpportunityAnalysis]
    evaluation: Optional[EvaluationScore]
    error: Optional[str]


def _analyze_node(state: OpportunityState) -> dict:
    idea = state["idea"]
    context = state.get("context") or "None"

    llm = get_llm_service()
    if llm.is_mock():
        return {"analysis": mock_analysis(idea)}

    model = llm.build_model()
    structured = model.with_structured_output(OpportunityAnalysis)
    messages = [
        SystemMessage(content=OPPORTUNITY_SYSTEM_PROMPT),
        HumanMessage(content=OPPORTUNITY_USER_TEMPLATE.format(idea=idea, context=context)),
    ]
    analysis = structured.invoke(messages)
    return {"analysis": analysis}


def _score_node(state: OpportunityState) -> dict:
    analysis = state["analysis"]
    if analysis is None:
        return {"error": "Analysis is missing; cannot compute evaluation."}
    return {"evaluation": compute_evaluation(analysis.criteria)}


def build_opportunity_graph():
    graph = StateGraph(OpportunityState)
    graph.add_node("analyze", _analyze_node)
    graph.add_node("score", _score_node)
    graph.set_entry_point("analyze")
    graph.add_edge("analyze", "score")
    graph.add_edge("score", END)
    return graph.compile()


_opportunity_graph = build_opportunity_graph()


async def analyze_opportunity(idea: str, context: Optional[str] = None) -> OpportunityResult:
    state: OpportunityState = {
        "idea": idea,
        "context": context,
        "analysis": None,
        "evaluation": None,
        "error": None,
    }
    result = await _opportunity_graph.ainvoke(state)

    analysis = result["analysis"]
    evaluation = result["evaluation"]
    if analysis is None or evaluation is None:
        raise RuntimeError(result.get("error") or "Opportunity analysis failed.")

    return OpportunityResult(idea=idea, analysis=analysis, evaluation=evaluation)
