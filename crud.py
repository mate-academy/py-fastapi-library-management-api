from sqlalchemy.orm import Session

import models
import schemas


def get_author(db: Session, author_id: int):
    return db.query(models.Author).filter(models.Author.id == author_id).first()

def get_authors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Author).offset(skip).limit(limit).all()

def create_author(db: Session, author: schemas.AuthorCreate):
    author = models.Author(**author.model_dump(exclude_unset=True))
    db.add(author)
    db.commit()
    db.refresh(author)
    return author

def get_book(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()

def get_books(db: Session, author_id: int | None = None, skip: int = 0, limit: int = 100):
    query = db.query(models.Book)
    if author_id:
        return query.filter(models.Author.id == author_id)
    return query.offset(skip).limit(limit).all()

def create_book(db: Session, book: schemas.BookCreate):
    author = get_author(db=db, author_id=book.author_id)
    if not author:
        return None
    book = models.Book(**book.model_dump(exclude_unset=True))
    db.add(book)
    db.commit()
    db.refresh(book)
    return book
