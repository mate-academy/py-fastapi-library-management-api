from typing import Generator

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

import crud
import models # noqa: F401
import schemas
from database import SessionLocal, engine, Base


Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@app.get("/authors/", response_model=list[schemas.Author])
def get_authors(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return crud.get_author_list(db, skip=skip, limit=limit)


@app.get(
    "/authors/{author_id}/",
    response_model=schemas.Author,
)
def get_author(author_id: int, db: Session = Depends(get_db)):
    db_author = crud.get_author_by_id(db, author_id)

    if db_author is None:
        raise HTTPException(status_code=404, detail="Author not found")

    return db_author


@app.post(
    "/authors/",
    response_model=schemas.Author,
    status_code=status.HTTP_201_CREATED
)
def create_author(author: schemas.AuthorCreate, db: Session = Depends(get_db)):
    db_author = crud.get_author_by_name(db, author.name)

    if db_author:
        raise HTTPException(status_code=400, detail="Author already exists")

    return crud.create_author(db, author)


@app.get("/books/", response_model=list[schemas.Book])
def get_books(
    author_id: int | None = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    return crud.get_book_list(
        author_id=author_id,
        db=db,
        skip=skip,
        limit=limit,
    )


@app.post(
    "/books/",
    response_model=schemas.Book,
    status_code=status.HTTP_201_CREATED,
)
def create_book(
    book: schemas.BookCreate,
    author_id: int,
    db: Session = Depends(get_db)
):
    db_author = crud.get_author_by_id(db, author_id)

    if db_author is None:
        raise HTTPException(status_code=404, detail="Author not found")

    return crud.create_book(db=db, book=book, author_id=author_id)

