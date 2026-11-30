from sqlalchemy.orm import Session

import models
import schemas
from models import Book


def get_all_authors(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Author).offset(skip).limit(limit).all()


def get_author_by_name(db: Session, name: str):
    return db.query(models.Author).filter_by(name=name).first()


def get_author_by_id(db: Session, id: int):
    return db.query(models.Author).filter_by(id=id).first()


def create_author(db: Session, author: schemas.AuthorCreate):
    db_author = models.Author(
        name=author.name,
        bio=author.bio,
    )
    db.add(db_author)
    db.commit()
    db.refresh(db_author)

    return db_author


def get_book_list(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Book).offset(skip).limit(limit).all()


def get_book(db: Session, id: int):
    return db.query(models.Book).filter_by(id=id).first()


def get_book_by_author(
        db: Session,
        author_id: int,
        skip: int = 0,
        limit: int = 100
):
    return (
        db.query(models.Book)
        .filter(models.Book.author_id == author_id)
        .offset(skip)
        .limit(limit)
        .all()
    )


def create_book(db: Session, book: schemas.BookCreate):
    db_book: Book = models.Book(
        title=book.title,
        summary=book.summary,
        publication_date=book.publication_date,
        author_id=book.author_id
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    return db_book
