from sqlalchemy import select
from sqlalchemy.orm import Session
from collections.abc import Sequence

import models
import schemas


def get_author_list(
    db: Session,
    skip: int = 0,
    limit: int = 100
) -> Sequence[models.Author]:
    stmt = (
        select(models.Author)
        .order_by(models.Author.id)
        .offset(skip)
        .limit(limit)
    )
    return db.scalars(stmt).all()


def get_author_by_id(db: Session, author_id: int) -> models.Author | None:
    return db.get(models.Author, author_id)


def create_author(
    db: Session,
    author: schemas.AuthorCreate,
) -> models.Author:
    db_author = models.Author(**author.model_dump())
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return db_author
