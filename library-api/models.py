from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Author(Base):
    __tablename__ = 'authors'

    id = Column(Integer, primary_key=True, index=True)  # noqa: VNE003
    name = Column(String, unique=True, index=True, nullable=False)
    bio = Column(String, nullable=True)

    books = relationship(
        'Book',
        back_populates='author',
        cascade='all, delete-orphan',
    )


class Book(Base):
    __tablename__ = 'books'

    id = Column(Integer, primary_key=True, index=True)  # noqa: VNE003
    title = Column(String, index=True, nullable=False)
    summary = Column(String, nullable=True)
    publication_date = Column(Date, nullable=True)
    author_id = Column(
        Integer,
        ForeignKey('authors.id'),
        nullable=False,
        index=True,
    )

    author = relationship('Author', back_populates='books')
