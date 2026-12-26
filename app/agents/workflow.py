
from langgraph.graph import StateGraph, START, END

from app.agents.workflow_state import ResearchWorkflowState

from app.agents.research_agent import research_agent
from app.agents.analyzer import research_analyzer
from app.agents.answer_generator import answer_generator

from app.rag.pipeline import RAGPipeline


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
# BUILD LANGGRAPH WORKFLOW
# ==========================================

def build_research_workflow():

    workflow = StateGraph(ResearchWorkflowState)

    # Register nodes.
    workflow.add_node("research", research_node)

    workflow.add_node(
        "rag_retrieval",
        rag_retrieval_node
    )

    workflow.add_node("analysis", analysis_node)

    workflow.add_node(
        "answer_generation",
        answer_generation_node
    )

    # Connect nodes.
    workflow.add_edge(START, "research")

    workflow.add_edge("research", "rag_retrieval")

    workflow.add_edge("rag_retrieval", "analysis")

    workflow.add_edge("analysis", "answer_generation")

    workflow.add_edge("answer_generation", END)

    return workflow.compile()


# Create compiled workflow.
research_workflow = build_research_workflow()
