
from app.services.tavily import tavily_service


def main():

    query = "Latest applications of AI agents in enterprise systems"

    results = tavily_service.search(
        query=query,
        max_results=5
    )

    print("\n========== WEB SEARCH RESULTS ==========\n")

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")
        print("Title:", result["title"])
        print("URL:", result["url"])
        print("Content:", result["content"][:300])
        print("Score:", result["score"])


if __name__ == "__main__":
    main()
