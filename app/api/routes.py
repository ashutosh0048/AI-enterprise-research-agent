
from fastapi import APIRouter, HTTPException

from app.api.schemas import (
    ChatRequest,
    ChatResponse,
    ResearchRequest,
    ResearchPlanResponse
)

from app.services.gemini import gemini_service
from app.agents.planner import research_planner


router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        response = gemini_service.generate_response(request.message)

        return ChatResponse(
            success=True,
            response=response
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI service temporarily unavailable."
        )


@router.post("/research/plan", response_model=ResearchPlanResponse)
def create_research_plan(request: ResearchRequest):

    try:
        plan = research_planner.create_plan(request.question)

        return ResearchPlanResponse(
            success=True,
            topic=plan.topic,
            objective=plan.objective,
            research_questions=plan.research_questions,
            search_queries=plan.search_queries,
            expected_sections=plan.expected_sections
        )

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"Research planning failed: {str(error)}"
        )
