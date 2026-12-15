from app.agents.scoring import compute_evaluation
from app.agents.schemas import CriterionScore
from app.agents.opportunity import analyze_opportunity


def _criteria(**scores: int) -> dict[str, CriterionScore]:
    return {name: CriterionScore(score=s, rationale="test") for name, s in scores.items()}


def test_evaluation_weighted_total():
    criteria = _criteria(
        problem_intensity=5,
        demand_evidence=4,
        technical_feasibility=3,
        differentiation=2,
        customer_access=1,
    )
    result = compute_evaluation(criteria)
    assert result.total == 3.5
    assert result.breakdown["problem_intensity"].weighted == 1.5
    assert result.breakdown["customer_access"].weighted == 0.1


def test_evaluation_missing_criterion_raises():
    criteria = _criteria(problem_intensity=5)
    try:
        compute_evaluation(criteria)
        assert False, "expected ValueError"
    except ValueError as exc:
        assert "demand_evidence" in str(exc)


async def test_analyze_opportunity_mock():
    result = await analyze_opportunity("IA pour optimiser la consommation énergétique des bâtiments")
    assert result.idea
    assert result.analysis.problem
    assert result.evaluation.total >= 0
    assert len(result.analysis.hypotheses) >= 1
