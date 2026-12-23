
from app.rag.chunker import document_chunker


def main():
    sources = [
        {
            "title": "AI in Enterprise",
            "url": "https://example.com/ai",
            "content": (
                "AI agents are transforming enterprise operations. "
                * 100
            )
        },
        {
            "title": "AI Security",
            "url": "https://example.com/security",
            "content": (
                "Security is important in AI systems. "
                * 100
            )
        }
    ]

    chunks = document_chunker.chunk_documents(sources)

    print("Total chunks:", len(chunks))

    for chunk in chunks:
        print("\nChunk ID:", chunk["chunk_id"])
        print("Source ID:", chunk["source_id"])
        print("Title:", chunk["title"])
        print("Content length:", len(chunk["content"]))
        print("Content:", chunk["content"][:150])


if __name__ == "__main__":
    main()
