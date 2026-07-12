
from knowledgeai.backend.app.services.ollama_service import OllamaService

class SummaryService:
    @staticmethod
    async def summarize_document(text: str):
        prompt = f"Summarize the following text concisely, highlighting the key points:\n\n{text}"
        return OllamaService.generate_response(prompt)
