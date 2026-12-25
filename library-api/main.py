from typing import Generator
from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy.orm import Session

import crud
import models
import schemas
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title='Library Management API', version='1.0.0')


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post(
    '/authors/',
    response_model=schemas.Author,
    status_code=status.HTTP_201_CREATED,
)
def create_author(
    author: schemas.AuthorCreate,
    db: Session = Depends(get_db),
) -> models.Author:
    existing = crud.get_author_by_name(db, name=author.name)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='An author with this name already exists.',
        )
    return crud.create_author(db=db, author=author)


@app.get('/authors/', response_model=list[schemas.Author])
def list_authors(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db),
) -> list[models.Author]:
    return crud.get_authors(db=db, skip=skip, limit=limit)


@app.get('/authors/{author_id}', response_model=schemas.Author)
def read_author(
    author_id: int,
    db: Session = Depends(get_db),
) -> models.Author:
    db_author = crud.get_author(db=db, author_id=author_id)
    if db_author is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Author not found.',
        )
    return db_author


@app.post(
    '/authors/{author_id}/books/',
    response_model=schemas.Book,
    status_code=status.HTTP_201_CREATED,
)
def create_book_for_author(
    author_id: int,
    book: schemas.BookCreate,
    db: Session = Depends(get_db),
) -> models.Book:
    db_author = crud.get_author(db=db, author_id=author_id)
    if db_author is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Author not found.',
        )
    return crud.create_author_book(db=db, book=book, author_id=author_id)


@app.get('/books/', response_model=list[schemas.Book])
def list_books(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    author_id: int | None = Query(default=None, ge=1),
    db: Session = Depends(get_db),
) -> list[models.Book]:
    return crud.get_books(
        db=db,
        skip=skip,
        limit=limit,
        author_id=author_id,
    )  # noqa: W292