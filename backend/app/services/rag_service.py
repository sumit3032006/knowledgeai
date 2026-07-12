
from knowledgeai.backend.app.services.vector_store_service import VectorStoreService
from knowledgeai.backend.app.services.ollama_service import OllamaService

class RAGService:
    def __init__(self):
        self.vector_store = VectorStoreService()

    async def get_answer(self, user_id: int, query: str):
        # 1. Retrieve relevant documents
        results = self.vector_store.query(user_id, query)
        
        if not results['documents'][0]:
            return {
                "answer": "I couldn't find this information inside your uploaded documents.",
                "sources": [],
                "confidence": 0.0
            }

        # 2. Construct prompt with context
        context = "\n".join(results['documents'][0])
        prompt = f"""
        Context information is below.
        ---------------------
        {context}
        ---------------------
        Given the context information and not prior knowledge, answer the query.
        If the answer is not in the context, inform the user that you couldn't find the information.
        
        Query: {query}
        Answer:
        """

        # 3. Generate response
        answer = OllamaService.generate_response(prompt)
        
        # 4. Format sources
        sources = []
        for i, meta in enumerate(results['metadatas'][0]):
            sources.append({
                "filename": meta.get("filename"),
                "page": meta.get("page", "N/A"),
                "content": results['documents'][0][i][:100] + "..."
            })

        return {
            "answer": answer,
            "sources": sources,
            "confidence": 0.85 # Placeholder for actual confidence score logic
        }
