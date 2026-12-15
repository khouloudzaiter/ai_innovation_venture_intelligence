from app.agents.schemas import CriterionScore, OpportunityAnalysis


def mock_analysis(idea: str) -> OpportunityAnalysis:
    """Deterministic fallback used when no LLM provider is configured."""
    return OpportunityAnalysis(
        problem=f"Problem derived from idea: {idea[:120]}",
        target_customer="Unspecified (mock mode - configure an LLM provider for real analysis)",
        potential_solution="No solution proposed yet (mock mode)",
        evidence_level="low",
        hypotheses=[
            "The problem is painful enough for a defined customer segment",
            "Existing alternatives fail to address the problem",
            "A technically feasible solution can be built",
        ],
        criteria={
            "problem_intensity": CriterionScore(
                score=1,
                rationale="Not enough evidence provided to assess problem intensity.",
            ),
            "demand_evidence": CriterionScore(
                score=1,
                rationale="No demand evidence available in mock mode.",
            ),
            "technical_feasibility": CriterionScore(
                score=1,
                rationale="Feasibility not yet assessed in mock mode.",
            ),
            "differentiation": CriterionScore(
                score=1,
                rationale="No competitive analysis available in mock mode.",
            ),
            "customer_access": CriterionScore(
                score=1,
                rationale="First customers not identified in mock mode.",
            ),
        },
    )
