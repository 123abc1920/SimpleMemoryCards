from pydantic import BaseModel, Field


class WordPairResponse(BaseModel):
    id: int
    word: str = Field(min_length=1)
    translation: str = Field(min_length=1)


class CreateWordPayload(BaseModel):
    word: str = Field(min_length=1)
    translation: str = Field(min_length=1)


class WordsListResponse(BaseModel):
    wordpairs: list[WordPairResponse]
