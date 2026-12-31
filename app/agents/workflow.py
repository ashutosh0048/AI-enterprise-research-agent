
from langgraph.graph import StateGraph, START, END

from app.agents.workflow_state import ResearchWorkflowState

from app.agents.research_agent import research_agent
from app.agents.analyzer import research_analyzer
from app.agents.answer_generator import answer_generator

from app.rag.pipeline import RAGPipeline
from app.agents.report_generator import report_generator

# ==========================================
# NODE 1: RESEARCH NODE
# ==========================================

def research_node(state: ResearchWorkflowState):

    print("\n[Research Node] Starting web research...")

    research_data = research_agent.conduct_research(
        state["question"]
    )

    print(
        "[Research Node] Sources collected:",
        research_data["total_sources"]
    )

    return {
        "research_data": research_data
    }


# ==========================================
# NODE 2: RAG RETRIEVAL NODE
# ==========================================

def rag_retrieval_node(state: ResearchWorkflowState):

    print("\n[RAG Node] Processing research documents...")

    research_data = state["research_data"]

    # Create a fresh pipeline for this workflow run.
    pipeline = RAGPipeline()

    total_chunks = pipeline.ingest_documents(
        research_data["sources"]
    )

    print("[RAG Node] Chunks created:", total_chunks)

    retrieved_chunks = pipeline.retrieve(
        query=state["question"],
        top_k=5
    )

    print(
        "[RAG Node] Relevant chunks retrieved:",
        len(retrieved_chunks)
    )

    return {
        "retrieved_chunks": retrieved_chunks,
        "total_chunks": total_chunks
    }


# ==========================================
# NODE 3: RESEARCH ANALYSIS NODE
# ==========================================

def analysis_node(state: ResearchWorkflowState):

    print("\n[Analysis Node] Analysing research...")

    analysis = research_analyzer.analyze(
        state["research_data"]
    )

    print("[Analysis Node] Analysis completed.")

    return {
        "analysis": analysis.model_dump()
    }


# ==========================================
# NODE 4: ANSWER GENERATION NODE
# ==========================================

def answer_generation_node(state: ResearchWorkflowState):

    print("\n[Answer Node] Generating final answer...")

    answer = answer_generator.generate(
        question=state["question"],
        retrieved_chunks=state["retrieved_chunks"]
    )

    print("[Answer Node] Answer generated successfully.")

    return {
        "generated_answer": answer
    }


# ==========================================
# NODE 5: REPORT GENERATION NODE
# ==========================================

def report_generation_node(state: ResearchWorkflowState):

    print("\n[Report Node] Generating research report...")

    report = report_generator.generate_report(
        question=state["question"],
        research_data=state["research_data"],
        retrieved_chunks=state["retrieved_chunks"],
        analysis=state["analysis"],
        generated_answer=state["generated_answer"]
    )

    print("[Report Node] Research report generated successfully.")

    return {
        "report": report
    }


# ==========================================
# CONDITIONAL ROUTING
# ==========================================

def route_after_research(state: ResearchWorkflowState):

    research_data = state.get("research_data", {})

    if research_data.get("sources"):
        return "continue"

    return "stop"


def route_after_retrieval(state: ResearchWorkflowState):

    if state.get("retrieved_chunks"):
        return "continue"

    return "stop"


# ==========================================
# ERROR HANDLING NODE
# ==========================================

def insufficient_evidence_node(state: ResearchWorkflowState):

    research_data = state.get("research_data", {})

    if not research_data.get("sources"):
        error_message = (
            "Research failed: No web sources were collected."
        )
    else:
        error_message = (
            "Research failed: No relevant evidence was retrieved."
        )

    print("\n[Workflow] " + error_message)

    return {
        "error": error_message
    }



# ==========================================
# BUILD LANGGRAPH WORKFLOW
# ==========================================


def build_research_workflow():

    workflow = StateGraph(ResearchWorkflowState)

    # Register nodes
    workflow.add_node("research", research_node)
    workflow.add_node("rag_retrieval", rag_retrieval_node)
    workflow.add_node("analysis", analysis_node)
    workflow.add_node("answer_generation", answer_generation_node)
    workflow.add_node("report_generation", report_generation_node)

    workflow.add_node(
        "insufficient_evidence",
        insufficient_evidence_node
    )

    # Starting point
    workflow.add_edge(START, "research")

    # Decision after research
    workflow.add_conditional_edges(
        "research",
        route_after_research,
        {
            "continue": "rag_retrieval",
            "stop": "insufficient_evidence"
        }
    )

    # Decision after retrieval
    workflow.add_conditional_edges(
        "rag_retrieval",
        route_after_retrieval,
        {
            "continue": "analysis",
            "stop": "insufficient_evidence"
        }
    )

    # Normal workflow
    workflow.add_edge("analysis", "answer_generation")
    workflow.add_edge("answer_generation", "report_generation")
    workflow.add_edge("report_generation", END)
    
    # Failure workflow
    workflow.add_edge("insufficient_evidence", END)

    return workflow.compile()


research_workflow = build_research_workflow()


# Create compiled workflow.
research_workflow = build_research_workflow()
