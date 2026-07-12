
from knowledgeai.backend.app.services.ollama_service import OllamaService
import json

class FlashcardService:
    @staticmethod
    async def generate_flashcards(text: str):
        prompt = f"Based on the following text, generate 5 flashcards in JSON format with 'question' and 'answer' keys:\n\n{text}"
        response = OllamaService.generate_response(prompt)
        try:
            # Simple extraction logic if LLM returns text around JSON
            start = response.find('[')
            end = response.rfind(']') + 1
            return json.loads(response[start:end])
        except:
            return []
