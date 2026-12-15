from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

import models
import schemas


# ---------- Authors ----------
def get_author(db: Session, author_id: int) -> models.Author | None:
    stmt = (
        select(models.Author)
        .options(selectinload(models.Author.books))
        .where(models.Author.id == author_id)
    )
    return db.scalars(stmt).first()


def get_author_by_name(db: Session, name: str) -> models.Author | None:
    stmt = select(models.Author).where(models.Author.name == name)
    return db.scalars(stmt).first()


def get_authors(db: Session, skip: int = 0, limit: int = 10) -> list[models.Author]:
    stmt = (
        select(models.Author)
        .options(selectinload(models.Author.books))
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(stmt).all())


def create_author(db: Session, author: schemas.AuthorCreate) -> models.Author:
    db_author = models.Author(**author.model_dump())
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author


# ---------- Books ----------
def get_books(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    author_id: int | None = None,
) -> list[models.Book]:
    stmt = select(models.Book)
    if author_id is not None:
        stmt = stmt.where(models.Book.author_id == author_id)
    stmt = stmt.offset(skip).limit(limit)
    return list(db.scalars(stmt).all())


def create_book_for_author(
    db: Session, book: schemas.BookCreate, author_id: int
) -> models.Book:
    db_book = models.Book(**book.model_dump(), author_id=author_id)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book
