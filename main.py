from collections.abc import Generator

from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import engine, SessionLocal


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API")


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/authors/", response_model=schemas.Author, status_code=201)
def create_author(
    author: schemas.AuthorCreate,
    db: Session = Depends(get_db),
):
    db_author = crud.get_author_by_name(db, author.name)

    if db_author:
        raise HTTPException(
            status_code=400,
            detail="Author already exists",
        )

    try:
        return crud.create_author(db, author)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Unable to create author",
        )


@app.get("/authors/", response_model=list[schemas.Author])
def read_authors(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1),
    db: Session = Depends(get_db),
):
    return crud.get_authors(db, skip=skip, limit=limit)


@app.get("/authors/{author_id}/", response_model=schemas.Author)
def read_author(
    author_id: int,
    db: Session = Depends(get_db),
):
    db_author = crud.get_author(db, author_id)

    if db_author is None:
        raise HTTPException(
            status_code=404,
            detail="Author not found",
        )

    return db_author


@app.post(
    "/authors/{author_id}/books/",
    response_model=schemas.Book,
    status_code=201,
)
def create_book(
    author_id: int,
    book: schemas.BookCreate,
    db: Session = Depends(get_db),
):
    db_author = crud.get_author(db, author_id)

    if db_author is None:
        raise HTTPException(
            status_code=404,
            detail="Author not found",
        )

    return crud.create_book(db, book, author_id)


@app.get("/books/", response_model=list[schemas.Book])
def read_books(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1),
    author_id: int | None = None,
    db: Session = Depends(get_db),
):
    if author_id is not None:
        return crud.get_books_by_author(
            db,
            author_id=author_id,
            skip=skip,
            limit=limit,
        )

    return crud.get_books(db, skip=skip, limit=limit)


@app.get(
    "/authors/{author_id}/books/",
    response_model=list[schemas.Book],
)
def read_author_books(
    author_id: int,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1),
    db: Session = Depends(get_db),
):
    db_author = crud.get_author(db, author_id)

    if db_author is None:
        raise HTTPException(
            status_code=404,
            detail="Author not found",
        )

    return crud.get_books_by_author(
        db,
        author_id=author_id,
        skip=skip,
        limit=limit,
    )
