from collections.abc import Generator
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

import crud
from database import Base, SessionLocal, engine
from schemas import AuthorCreate, AuthorResponse, BookCreate, BookResponse

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


DBSession = Annotated[Session, Depends(get_db)]


@app.post("/authors/", response_model=AuthorResponse)
def create_author(payload: AuthorCreate, db: DBSession):
    return crud.create_author(db, payload)


@app.get("/authors/", response_model=list[AuthorResponse])
def get_authors(
    db: DBSession,
    skip: int = 0,
    limit: int = 10,
):
    return crud.authors_list(db, skip=skip, limit=limit)


@app.get("/authors/{author_id}/", response_model=AuthorResponse)
def get_author(author_id: int, db: DBSession):
    author = crud.get_author_by_id(db, author_id)

    if author is None:
        raise HTTPException(status_code=404, detail="Author not found")

    return author


@app.post("/authors/{author_id}/books/", response_model=BookResponse)
def create_book(
    author_id: int,
    payload: BookCreate,
    db: DBSession,
):
    author = crud.get_author_by_id(db, author_id)

    if author is None:
        raise HTTPException(status_code=404, detail="Author not found")

    return crud.create_book(db, payload, author_id=author_id)


@app.get("/books/", response_model=list[BookResponse])
def get_books(
    db: DBSession,
    skip: int = 0,
    limit: int = 10,
    author_id: int | None = None,
):
    return crud.books_list(
        db,
        skip=skip,
        limit=limit,
        author_id=author_id,
    )
