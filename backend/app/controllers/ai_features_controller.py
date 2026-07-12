
from knowledgeai.backend.app.services.summary_service import SummaryService
from knowledgeai.backend.app.services.flashcard_service import FlashcardService
from knowledgeai.backend.app.services.quiz_service import QuizService
from knowledgeai.backend.app.services.library_search_service import LibrarySearchService

class AIFeaturesController:
    @staticmethod
    async def get_summary(text: str):
        return await SummaryService.summarize_document(text)

    @staticmethod
    async def get_flashcards(text: str):
        return await FlashcardService.generate_flashcards(text)

    @staticmethod
    async def get_quiz(text: str):
        return await QuizService.generate_quiz(text)

    @staticmethod
    async def search_library(user_id: int, query: str):
        search_service = LibrarySearchService()
        return await search_service.search_all(user_id, query)
