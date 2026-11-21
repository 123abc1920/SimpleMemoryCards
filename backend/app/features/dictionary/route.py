from fastapi import APIRouter, Depends, WebSocket, status

router = APIRouter(tags=["Dictionary"])


@router.get(
    "/api/v1/word",
    status_code=status.HTTP_200_OK,
)
async def get_word():
    pass


@router.post(
    "/api/v1/word",
    status_code=status.HTTP_201_CREATED,
)
async def set_word():
    pass


@router.delete(
    "/api/v1/word",
    status_code=status.HTTP_200_OK,
)
async def delete_word():
    pass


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
async def find_word():
    pass
