
from typing import Any, TypedDict, NotRequired


class ResearchWorkflowState(TypedDict):

    # Original user research question
    question: str

    # Research Agent output
    research_data: NotRequired[dict[str, Any]]

    # Retrieved evidence from FAISS
    retrieved_chunks: NotRequired[list[dict[str, Any]]]

    # Research Analyzer output
    analysis: NotRequired[dict[str, Any]]

    # Final generated answer
    generated_answer: NotRequired[dict[str, Any]]

    # Total chunks created
    total_chunks: NotRequired[int]

    # Workflow error information
    error: NotRequired[str]

    report: NotRequired[str]
