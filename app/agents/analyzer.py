
import json

from pydantic import BaseModel, Field

from app.services.gemini import gemini_service


# 1. Define the structure of individual findings

class ResearchFinding(BaseModel):
    finding: str
    explanation: str
    source_ids: list[str] = Field(min_length=1)


# 2. Define the complete analysis structure

class ResearchAnalysis(BaseModel):
    executive_summary: str
    key_findings: list[ResearchFinding]
    benefits: list[str]
    risks: list[str]
    opportunities: list[str]
    evidence_gaps: list[str]


# 3. Create the analyzer agent

class ResearchAnalyzer:

    def __init__(self):
        self.llm = gemini_service

    def analyze(self, research_data: dict) -> ResearchAnalysis:

        sources = research_data.get("sources", [])

        if not sources:
            raise ValueError("No research sources available.")

        # Assign a unique ID to each source

        formatted_sources = []

        for index, source in enumerate(sources, start=1):

            formatted_sources.append({
                "source_id": f"S{index}",
                "title": source.get("title", ""),
                "url": source.get("url", ""),
                "content": source.get("content", "")[:2000]
            })

        # Extract allowed source IDs

        valid_ids = {
            source["source_id"]
            for source in formatted_sources
        }

        allowed_ids = ", ".join(sorted(valid_ids))

        # Prepare the LLM prompt

        prompt = f"""
You are an expert enterprise research analyst.

Analyse the following research material.

RESEARCH QUESTION:
{research_data.get("question", "")}

SOURCES:
{json.dumps(formatted_sources, indent=2)}

ALLOWED SOURCE IDS:
{allowed_ids}

YOUR TASK:

1. Generate an executive summary.
2. Identify important research findings.
3. Explain every finding.
4. Associate findings with relevant source IDs.
5. Identify business benefits.
6. Identify potential risks.
7. Identify future opportunities.
8. Identify evidence gaps.

IMPORTANT RULES:

- Use only the supplied source content.
- Do not invent statistics or facts.
- Do not treat source claims as independently verified facts.
- Clearly identify insufficient or conflicting evidence.
- Use ONLY the source IDs listed under ALLOWED SOURCE IDS.
- Never create new source IDs.
- Never use chunk IDs.
- Every finding must have at least one valid source ID.
- Return valid JSON only.
- Do not include Markdown code fences.

REQUIRED JSON FORMAT:

{{
    "executive_summary": "Research summary",

    "key_findings": [
        {{
            "finding": "Finding title",
            "explanation": "Detailed explanation",
            "source_ids": ["S1", "S2"]
        }}
    ],

    "benefits": ["Benefit 1"],
    "risks": ["Risk 1"],
    "opportunities": ["Opportunity 1"],
    "evidence_gaps": ["Evidence gap 1"]
}}
"""

        # Generate analysis using Gemini

        response = self.llm.generate_response(prompt)

        try:

            # Parse Gemini response

            cleaned_response = response.strip()

            if cleaned_response.startswith("```"):
                cleaned_response = cleaned_response.split("\n", 1)[1]
                cleaned_response = cleaned_response.rsplit("```", 1)[0]

            data = json.loads(cleaned_response)

            # Validate structured output using Pydantic

            analysis = ResearchAnalysis.model_validate(data)

            # Strict source reference validation

            for finding in analysis.key_findings:

                invalid_ids = (
                    set(finding.source_ids) - valid_ids
                )

                if invalid_ids:
                    raise ValueError(
                        f"Unknown source IDs found: {invalid_ids}"
                    )

            return analysis

        except (json.JSONDecodeError, ValueError) as error:

            raise ValueError(
                f"Research analysis failed: {error}"
            ) from error


# Create reusable analyzer instance

research_analyzer = ResearchAnalyzer()
