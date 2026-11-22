from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models import WordPair


class WordRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def add_word(self, word: str, translation: str) -> WordPair:
        word_pair = WordPair(word=word, translation=translation)
        self.session.add(word_pair)
        await self.session.commit()
        await self.session.refresh(word_pair)

        return word_pair
