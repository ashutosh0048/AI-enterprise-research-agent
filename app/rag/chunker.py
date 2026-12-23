
from typing import Any


class DocumentChunker:
    def __init__(
        self,
        chunk_size: int = 1000,
        overlap: int = 150
    ):
        if chunk_size <= 0:
            raise ValueError("Chunk size must be positive.")

        if overlap < 0 or overlap >= chunk_size:
            raise ValueError(
                "Overlap must be non-negative and smaller than chunk size."
            )

        self.chunk_size = chunk_size
        self.overlap = overlap

    def split_text(self, text: str) -> list[str]:
        if not text or not text.strip():
            return []

        text = text.strip()
        chunks = []
        start = 0

        while start < len(text):
            end = min(start + self.chunk_size, len(text))

            # Prefer ending at a word boundary.
            if end < len(text):
                boundary = text.rfind(" ", start, end)

                if boundary > start:
                    end = boundary

            chunk = text[start:end].strip()

            if chunk:
                chunks.append(chunk)

            if end >= len(text):
                break

            start = end - self.overlap

        return chunks

    def chunk_documents(
        self,
        sources: list[dict[str, Any]]
    ) -> list[dict[str, Any]]:
        all_chunks = []

        for source_index, source in enumerate(sources, start=1):
            content = source.get("content", "")

            if not content or not content.strip():
                continue

            source_id = f"S{source_index}"
            text_chunks = self.split_text(content)

            for chunk_index, chunk_text in enumerate(
                text_chunks, start=1
            ):
                all_chunks.append({
                    "chunk_id": f"{source_id}_C{chunk_index}",
                    "source_id": source_id,
                    "title": source.get("title", ""),
                    "url": source.get("url", ""),
                    "content": chunk_text
                })

        return all_chunks


document_chunker = DocumentChunker()
