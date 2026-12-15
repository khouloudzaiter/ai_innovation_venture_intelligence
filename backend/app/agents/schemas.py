from pydantic import BaseModel, Field


class CriterionScore(BaseModel):
    """A single scored evaluation criterion (0-5) with a justification."""

    score: int = Field(ge=0, le=5, description="Score from 0 to 5")
    rationale: str = Field(description="Why this score was given")


class OpportunityAnalysis(BaseModel):
    """Structured output produced by the Opportunity Intelligence Agent."""

    problem: str = Field(description="The business problem being addressed")
    target_customer: str = Field(description="The customer segment facing this problem")
    potential_solution: str = Field(description="The proposed solution or approach")
    evidence_level: str = Field(
        description="Confidence in the evidence: low, medium, or high"
    )
    hypotheses: list[str] = Field(
        description="Assumptions that still need to be validated"
    )
    criteria: dict[str, CriterionScore] = Field(
        description=(
            "Scores for each evaluation criterion: problem_intensity, "
            "demand_evidence, technical_feasibility, differentiation, "
            "customer_access"
        )
    )


class EvaluationBreakdown(BaseModel):
    score: int = Field(ge=0, le=5)
    weight: float
    weighted: float


class EvaluationScore(BaseModel):
    total: float = Field(description="Weighted total score between 0 and 5")
    breakdown: dict[str, EvaluationBreakdown] = Field(
        description="Per-criterion score, weight and weighted contribution"
    )


class OpportunityResult(BaseModel):
    """Full opportunity dossier returned to the API consumer."""

    idea: str
    analysis: OpportunityAnalysis
    evaluation: EvaluationScore
