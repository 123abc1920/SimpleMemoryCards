from sqlalchemy import delete, or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models import WordPair
import random


class WordRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def add_word(self, word: str, translation: str) -> WordPair:
        word_pair = WordPair(word=word, translation=translation)
        self.session.add(word_pair)
        await self.session.commit()
        await self.session.refresh(word_pair)

        return word_pair

    async def search_word(self, text: str | None = None) -> list[WordPair]:
        if text is None or text == "":
            all_pairs = (await self.session.scalars(select(WordPair))).all()
            return all_pairs

        stmt = select(WordPair).where(
            or_(
                WordPair.word.ilike(f"%{text}%"),
                WordPair.translation.ilike(f"%{text}%"),
            )
        )
        result = await self.session.scalars(stmt)
        return list(result.all())

    async def delete_word(self, id: int) -> int:
        await self.session.execute(delete(WordPair).where(WordPair.id == id))
        await self.session.commit()
        return id

    async def update_word(
        self, id: int, word: str, translation: str
    ) -> WordPair | None:
        result = await self.session.scalars(select(WordPair).where(WordPair.id == id))
        word_pair: WordPair = result.one_or_none()

        if word_pair is None:
            return word_pair

        word_pair.word = word
        word_pair.translation = translation
        await self.session.commit()
        await self.session.refresh(word_pair)

        return word_pair

    async def get_word(self, id: int) -> WordPair | None:
        stmt = select(WordPair).where(WordPair.id == id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_random_word(self) -> WordPair | None:
        result = await self.session.execute(select(WordPair))
        wordpairs = list(result.scalars().all())

        if len(wordpairs) == 0:
            return None

        index = random.randint(0, len(wordpairs) - 1)
        return wordpairs[index]
