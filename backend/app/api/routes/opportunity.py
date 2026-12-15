from fastapi import APIRouter

from app.agents.opportunity import analyze_opportunity
from app.agents.schemas import OpportunityResult
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/opportunities", tags=["opportunities"])


class AnalyzeRequest(BaseModel):
    idea: str = Field(min_length=3, description="The raw idea or industrial problem")
    context: str | None = Field(default=None, description="Optional additional context")


@router.post("/analyze", response_model=OpportunityResult)
async def analyze(request: AnalyzeRequest) -> OpportunityResult:
    return await analyze_opportunity(request.idea, request.context)
