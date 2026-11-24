from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.db.sessions import get_session
from .schemas import (
    CreateWordPayload,
    DeletedIdResponse,
    WordsListResponse,
    WordPairResponse,
)

from app.repositories.word_repository import WordRepository
from app.services.word_service import WordService
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(tags=["Dictionary"])


def get_word_repository(
    session: Annotated[AsyncSession, Depends(get_session)],
) -> WordRepository:
    return WordRepository(session)


def get_word_service(
    repository: Annotated[WordRepository, Depends(get_word_repository)],
) -> WordService:
    return WordService(repository)


@router.post(
    "/api/v1/word",
    status_code=status.HTTP_201_CREATED,
)
async def set_word(
    payload: CreateWordPayload,
    service: Annotated[WordService, Depends(get_word_service)],
):
    wordpair = await service.add_word(
        word=payload.word, translation=payload.translation
    )
    return WordPairResponse(
        id=wordpair.id, word=wordpair.word, translation=wordpair.translation
    )


@router.get(
    "/api/v1/word",
    status_code=status.HTTP_200_OK,
)
async def get_word() -> WordPairResponse:
    return WordPairResponse(word="test", translation="test2")


@router.delete(
    "/api/v1/word/{id}",
    status_code=status.HTTP_200_OK,
)
async def delete_word(
    id: int,
    service: Annotated[WordService, Depends(get_word_service)],
) -> DeletedIdResponse:
    deleted_id = await service.delete_word(id)
    return DeletedIdResponse(id=deleted_id)


@router.put(
    "/api/v1/word",
    status_code=status.HTTP_200_OK,
)
async def update_word():
    pass


@router.get(
    "/api/v1/search",
    status_code=status.HTTP_200_OK,
)
async def find_word(
    service: Annotated[WordService, Depends(get_word_service)],
    text: str | None = None,
):
    search_result = await service.search_word(text)
    return WordsListResponse(wordpairs=search_result)
