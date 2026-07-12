
from knowledgeai.backend.app.services.ollama_service import OllamaService
import json

class QuizService:
    @staticmethod
    async def generate_quiz(text: str):
        prompt = f"Based on the following text, generate a 3-question multiple choice quiz in JSON format. Each question should have 'question', 'options' (list), and 'correct_answer':\n\n{text}"
        response = OllamaService.generate_response(prompt)
        try:
            start = response.find('[')
            end = response.rfind(']') + 1
            return json.loads(response[start:end])
        except:
            return []
