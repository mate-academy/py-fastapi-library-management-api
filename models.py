from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Author(Base):
   __tablename__ = 'authors'
   id = Column(Integer, primary_key=True)
   name = Column(String(100), unique=True, index=True)
   bio = Column(String)
   books = relationship("Book", back_populates="author")

class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    summary = Column(String)
    publication_date = Column(DateTime)
    author = relationship("Author", back_populates="books")
    author_id = Column(Integer, ForeignKey('authors.id'))