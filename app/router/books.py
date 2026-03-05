from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.models.models import Book
from app.models.schema import BookResponse
from app.models.settings import get_db

book_router = APIRouter(prefix="/book", tags=["Book"])


@book_router.get(path="/", response_model=list[(BookResponse)])
def get_book(db: Session = Depends(get_db)):
    book_query = select(Book)
    book_data = db.exec(book_query).all()
    return book_data


@book_router.get(path="/{book_id}", response_model=BookResponse)
def get_book_by_id(book_id: int, db: Session = Depends(get_db)):
    book = db.get(Book, book_id)
    return book
