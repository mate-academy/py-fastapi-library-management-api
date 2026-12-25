from datetime import date

from pydantic import BaseModel, ConfigDict


class BookCreate(BaseModel):
    title: str
    summary: str
    publication_date: date


class BookResponse(BookCreate):
    id: int
    author_id: int

    model_config = ConfigDict(from_attributes=True)


class AuthorCreate(BaseModel):
    name: str
    bio: str


class AuthorResponse(AuthorCreate):
    id: int
    books: list[BookResponse]

    model_config = ConfigDict(from_attributes=True)
