
import requests

class EmbeddingService:
    OLLAMA_URL = "http://ollama:11434/api/embeddings"
    MODEL = "nomic-embed-text"

    @staticmethod
    def get_embeddings(text: str):
        try:
            response = requests.post(
                EmbeddingService.OLLAMA_URL,
                json={"model": EmbeddingService.MODEL, "prompt": text}
            )
            response.raise_for_status()
            return response.json()["embedding"]
        except Exception as e:
            print(f"Embedding error: {e}")
            return None
