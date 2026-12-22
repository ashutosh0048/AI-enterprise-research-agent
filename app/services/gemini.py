from google import genai

from app.core.config import settings


class GeminiService:

    def __init__(self):

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = settings.GEMINI_MODEL

    def generate_response(self, prompt: str) -> str:

        response = self.client.interactions.create(
            model=self.model,
            input=prompt,
            store=False
        )

        return response.output_text


gemini_service = GeminiService()