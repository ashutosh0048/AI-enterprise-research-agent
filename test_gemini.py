from app.services.gemini import gemini_service


def main():

    prompt = """
    You are an AI research assistant.

    Explain how Retrieval Augmented Generation (RAG)
    works in an enterprise AI application.

    Explain it in simple technical language.
    """

    response = gemini_service.generate_response(prompt)

    print("\n========== GEMINI RESPONSE ==========\n")

    print(response)


if __name__ == "__main__":
    main()