from typing import List

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas

from database import SessionLocal, Base, engine

import models


Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db() -> Session:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.get("/authors/", response_model=List[schemas.Author])
def read_authors(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    return crud.get_all_authors(db, skip, limit)

@app.post("/authors/", response_model=schemas.Author)
def create_author(
        author: schemas.AuthorCreate,
        db: Session = Depends(get_db),
):
    db_author = crud.get_author_by_name(db, author.name)
    if db_author:
        raise HTTPException(status_code=400, detail="Author already exists")

    return crud.create_author(db, author)

@app.get("/authors/{author_id}/", response_model=schemas.Author)
def read_author(author_id: int, db: Session = Depends(get_db)):
    return crud.get_author_by_id(db, author_id)

@app.get("/books/", response_model=List[schemas.Book])
def read_books(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    return crud.get_all_books(db, skip, limit)

@app.post("/books/", response_model=schemas.Book)
def create_book(
        book: schemas.BookCreate,
        db: Session = Depends(get_db),
):
    db_author = crud.get_author_by_id(db, book.author_id)
    if not db_author:
        raise HTTPException(status_code=400, detail="Author does not exist")

    return crud.create_book(db, book)

@app.get("/authors/{author_id}/books/", response_model=List[schemas.Book])
def read_book(author_id: int, db: Session = Depends(get_db)):
    return crud.get_book_by_author_id(db, author_id)
