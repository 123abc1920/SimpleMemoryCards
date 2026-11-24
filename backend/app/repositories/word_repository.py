from sqlalchemy import delete, or_, select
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
