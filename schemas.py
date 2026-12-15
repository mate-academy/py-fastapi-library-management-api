from datetime import date

from pydantic import BaseModel, ConfigDict, Field


# ---------- Book ----------
class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    summary: str | None = None
    publication_date: date | None = None


class BookCreate(BookBase):
    pass


class Book(BookBase):
    id: int
    author_id: int

    model_config = ConfigDict(from_attributes=True)


# ---------- Author ----------
class AuthorBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    bio: str | None = None


class AuthorCreate(AuthorBase):
    pass


class Author(AuthorBase):
    id: int
    books: list[Book] = []

    model_config = ConfigDict(from_attributes=True)
