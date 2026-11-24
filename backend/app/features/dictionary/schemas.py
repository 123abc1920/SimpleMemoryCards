from pydantic import BaseModel, ConfigDict, Field


class WordPairResponse(BaseModel):
    id: int
    word: str = Field(min_length=1)
    translation: str = Field(min_length=1)

    model_config = ConfigDict(from_attributes=True)


class CreateWordPayload(BaseModel):
    word: str = Field(min_length=1)
    translation: str = Field(min_length=1)


class UpdateWordPayload(BaseModel):
    id: int
    word: str = Field(min_length=1)
    translation: str = Field(min_length=1)


class WordsListResponse(BaseModel):
    wordpairs: list[WordPairResponse]


class DeletedIdResponse(BaseModel):
    id: int
