from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BookBase(BaseModel):
    title: str = Field(..., max_length=100)
    summary: str | None = Field(..., max_length=200)
    summary: str
    publication_date: datetime | None = None

class BookCreate(BookBase):
    author_id: int = Field(..., gt=0)

class BookSummary(BookBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    summary: str
    publication_date: datetime | None = None

class AuthorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    books: list[BookSummary] = []

class AuthorBase(BaseModel):
    name : str = Field(..., max_length=100)
    bio : str | None = Field(default=None, max_length=100)

class AuthorCreate(AuthorBase):
    pass

class AuthorSummary(AuthorBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    bio: str | None = None

class BookResponse(BookBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    author_id: int
    author: AuthorSummary | None = None