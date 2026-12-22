
import json

from pydantic import BaseModel, Field

from app.services.gemini import gemini_service


class ResearchPlan(BaseModel):
    topic: str
    objective: str
    research_questions: list[str] = Field(min_length=2)
    search_queries: list[str] = Field(min_length=2)
    expected_sections: list[str] = Field(min_length=2)


class ResearchPlanner:

    def __init__(self):
        self.llm = gemini_service

    def create_plan(self, question: str) -> ResearchPlan:

        prompt = f"""
        You are an expert enterprise research planning agent.

        Your task is to convert the user's research question
        into a structured research plan.

        USER QUESTION:
        {question}

        Create:
        1. A concise research topic.
        2. A clear research objective.
        3. At least 3 specific research questions.
        4. At least 5 useful search queries.
        5. At least 4 expected report sections.

        Return ONLY valid JSON using this exact structure:

        {{
            "topic": "Research topic",
            "objective": "Research objective",
            "research_questions": [
                "Question 1",
                "Question 2"
            ],
            "search_queries": [
                "Search query 1",
                "Search query 2"
            ],
            "expected_sections": [
                "Introduction",
                "Key Findings"
            ]
        }}

        Do not include Markdown formatting or explanations outside JSON.
        """

        response = self.llm.generate_response(prompt)

        try:
            data = json.loads(response)
            return ResearchPlan.model_validate(data)

        except (json.JSONDecodeError, ValueError) as error:
            raise ValueError(
                f"Could not generate a valid research plan: {error}"
            ) from error


research_planner = ResearchPlanner()
