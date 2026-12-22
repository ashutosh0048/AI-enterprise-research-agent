
from app.agents.planner import research_planner
from app.services.tavily import tavily_service


class ResearchAgent:

    def __init__(self):
        self.planner = research_planner
        self.search = tavily_service

    def conduct_research(self, question: str) -> dict:

        # Step 1: Generate research plan
        plan = self.planner.create_plan(question)

        # Step 2: Execute generated search queries
        all_sources = []
        visited_urls = set()

        for query in plan.search_queries[:5]:

            results = self.search.search(
                query=query,
                max_results=3
            )

            # Step 3: Collect unique sources
            for result in results:

                url = result.get("url")

                if not url or url in visited_urls:
                    continue

                visited_urls.add(url)

                all_sources.append({
                    "query": query,
                    "title": result.get("title", ""),
                    "url": url,
                    "content": result.get("content", ""),
                    "score": result.get("score", 0)
                })

        # Step 4: Return complete research data
        return {
            "question": question,
            "plan": plan.model_dump(),
            "total_sources": len(all_sources),
            "sources": all_sources
        }


research_agent = ResearchAgent()
