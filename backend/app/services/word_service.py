from app.repositories.word_repository import WordRepository
from app.db.models import WordPair


class WordService:
    def __init__(self, repository: WordRepository) -> None:
        self.repository = repository

    async def add_word(self, word: str, translation: str) -> WordPair:
        return await self.repository.add_word(word=word, translation=translation)

    async def search_word(self, text: str | None = None) -> list[WordPair]:
        return await self.repository.search_word(text)

    async def delete_word(self, id: int):
        deleted_id = await self.repository.delete_word(id)
        return deleted_id

    async def update_word(
        self, id: int, word: str, translation: str
    ) -> WordPair | None:
        return await self.repository.update_word(id, word, translation)
