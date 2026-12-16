from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

import crud
import schemas
from database import Base, engine, get_db
from schemas import AuthorCreate, BookCreate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library management API")

@app.get("/books/{book_id}", response_model=schemas.BookResponse)
async def get_book(book_id: int, db: Session = Depends(get_db)):
    db_book = crud.get_book(db, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@app.get("/books", response_model=list[schemas.BookResponse])
async def get_books(db: Session = Depends(get_db), author_id: int | None = None, skip: int = 0, limit: int = 100):
    return crud.get_books(db, author_id, skip, limit)

@app.post("/books", response_model=schemas.BookResponse, status_code=status.HTTP_201_CREATED)
async def create_book(book: BookCreate, db: Session = Depends(get_db)):
    book_db =  crud.create_book(db, book)
    if not book_db:
        raise HTTPException(status_code=404, detail="Author not exist")
    return book_db

@app.get("/authors/{author_id}", response_model=schemas.AuthorResponse)
async def get_author(author_id: int, db: Session = Depends(get_db)):
    author_db = crud.get_author(db, author_id)
    if not author_db:
        raise HTTPException(status_code=404, detail="Author not found")
    return author_db

@app.get("/authors", response_model=list[schemas.AuthorResponse])
async def get_authors(db: Session = Depends(get_db), skip: int = 0, limit: int = 100):
    return crud.get_authors(db, skip, limit)

@app.post("/authors", response_model=schemas.AuthorResponse, status_code=status.HTTP_201_CREATED)
async def create_author(author: AuthorCreate, db: Session = Depends(get_db)):
    return crud.create_author(db, author)
