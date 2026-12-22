
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=10000)


class ChatResponse(BaseModel):
    success: bool
    response: str


class ResearchRequest(BaseModel):
    question: str = Field(min_length=5, max_length=5000)


class ResearchPlanResponse(BaseModel):
    success: bool
    topic: str
    objective: str
    research_questions: list[str]
    search_queries: list[str]
    expected_sections: list[str]
