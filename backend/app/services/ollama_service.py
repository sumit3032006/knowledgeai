
import requests
import json

class OllamaService:
    OLLAMA_URL = "http://ollama:11434/api/generate"
    MODEL = "llama3"

    @staticmethod
    def generate_response(prompt: str, stream: bool = False):
        payload = {
            "model": OllamaService.MODEL,
            "prompt": prompt,
            "stream": stream
        }
        
        try:
            response = requests.post(OllamaService.OLLAMA_URL, json=payload, stream=stream)
            response.raise_for_status()
            
            if stream:
                return response.iter_lines()
            else:
                return response.json()["response"]
        except Exception as e:
            print(f"Ollama generation error: {e}")
            return "I'm sorry, I encountered an error while processing your request."
