
from app.agents.research_agent import research_agent
from app.rag.pipeline import RAGPipeline


class RAGResearchAgent:

    def __init__(self):
        self.research_agent = research_agent
        self.rag_pipeline = RAGPipeline()

    def research_and_retrieve(
        self,
        question: str,
        top_k: int = 5
    ) -> dict:

        # Step 1: Conduct web research.
        research_data = self.research_agent.conduct_research(question)

        # Step 2: Ingest collected research sources.
        total_chunks = self.rag_pipeline.ingest_documents(
            research_data["sources"]
        )

        # Step 3: Retrieve relevant evidence.
        retrieved_chunks = self.rag_pipeline.retrieve(
            query=question,
            top_k=top_k
        )

        return {
            "question": question,
            "total_sources": research_data["total_sources"],
            "total_chunks": total_chunks,
            "retrieved_chunks": retrieved_chunks
        }


rag_research_agent = RAGResearchAgent()
