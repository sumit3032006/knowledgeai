
import chromadb
from chromadb.config import Settings

class VectorStoreService:
    def __init__(self):
        self.client = chromadb.HttpClient(host='chromadb', port=8000)

    def get_or_create_collection(self, user_id: int):
        return self.client.get_or_create_collection(name=f"user_{user_id}")

    def add_documents(self, user_id: int, chunks: list, ids: list, metadatas: list):
        collection = self.get_or_create_collection(user_id)
        collection.add(
            documents=chunks,
            ids=ids,
            metadatas=metadatas
        )

    def query(self, user_id: int, query_text: str, n_results: int = 5):
        collection = self.get_or_create_collection(user_id)
        return collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
