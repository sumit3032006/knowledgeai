
from knowledgeai.backend.app.services.vector_store_service import VectorStoreService

class LibrarySearchService:
    def __init__(self):
        self.vector_store = VectorStoreService()

    async def search_all(self, user_id: int, query: str):
        # Search across the entire user collection
        results = self.vector_store.query(user_id, query, n_results=10)
        
        formatted_results = []
        for i, doc in enumerate(results['documents'][0]):
            formatted_results.append({
                "content": doc[:200] + "...",
                "metadata": results['metadatas'][0][i]
            })
        return formatted_results
