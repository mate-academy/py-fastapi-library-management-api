from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from models import Author, Book
from schemas import AuthorCreate, BookCreate


def authors_list(
    db: Session,
    skip: int = 0,
    limit: int = 10,
):
    query = (
        select(Author)
        .options(selectinload(Author.books))
        .order_by(Author.id)
        .offset(skip)
        .limit(limit)
    )

    return db.scalars(query).all()


def get_author_by_id(db: Session, author_id: int):
    query = (
        select(Author)
        .options(selectinload(Author.books))
        .where(Author.id == author_id)
    )

    return db.scalar(query)


def create_author(db: Session, payload: AuthorCreate):
    author = Author(**payload.model_dump())

    db.add(author)
    db.commit()
    db.refresh(author)

    return author


def books_list(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    author_id: int | None = None,
):
    query = select(Book)

    if author_id is not None:
        query = query.where(Book.author_id == author_id)

    query = query.order_by(Book.id).offset(skip).limit(limit)

    return db.scalars(query).all()


def create_book(db: Session, payload: BookCreate, author_id: int):
    book = Book(
        **payload.model_dump(),
        author_id=author_id,
    )

    db.add(book)
    db.commit()
    db.refresh(book)

    return book
