from app.repositories.word_repository import WordRepository
from app.db.models import WordPair


class WordService:
    def __init__(self, repository: WordRepository) -> None:
        self.repository = repository

    async def add_word(self, word: str, translation: str) -> WordPair:
        return await self.repository.add_word(word=word, translation=translation)

    async def search_word(self, text: str | None = None) -> list[WordPair]:
        return await self.repository.search_word(text)
