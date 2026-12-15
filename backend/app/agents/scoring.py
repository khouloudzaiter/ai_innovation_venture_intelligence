from app.agents.schemas import CriterionScore, EvaluationBreakdown, EvaluationScore

# Weights defined in the opportunity evaluation grid (section 5 of the spec).
WEIGHTS: dict[str, float] = {
    "problem_intensity": 0.30,
    "demand_evidence": 0.25,
    "technical_feasibility": 0.20,
    "differentiation": 0.15,
    "customer_access": 0.10,
}

EXPECTED_CRITERIA = tuple(WEIGHTS.keys())


def compute_evaluation(criteria: dict[str, CriterionScore]) -> EvaluationScore:
    """Compute the weighted opportunity score deterministically.

    The final score is a transparent weighted sum of 0-5 sub-scores, not an LLM
    opinion, so results remain explainable.
    """
    breakdown: dict[str, EvaluationBreakdown] = {}
    total = 0.0

    for name, weight in WEIGHTS.items():
        criterion = criteria.get(name)
        if criterion is None:
            raise ValueError(f"Missing evaluation criterion: {name}")

        weighted = round(criterion.score * weight, 4)
        total += weighted
        breakdown[name] = EvaluationBreakdown(
            score=criterion.score,
            weight=weight,
            weighted=weighted,
        )

    return EvaluationScore(total=round(total, 2), breakdown=breakdown)
