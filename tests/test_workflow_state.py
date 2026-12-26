
from app.agents.workflow_state import ResearchWorkflowState


def main():

    state: ResearchWorkflowState = {
        "question": "How does AI improve enterprise productivity?"
    }

    print("Initial Workflow State:")
    print(state)

    state["research_data"] = {
        "total_sources": 15,
        "sources": []
    }

    print("\nUpdated Workflow State:")
    print(state)

    print("\nWorkflow state test successful!")


if __name__ == "__main__":
    main()
