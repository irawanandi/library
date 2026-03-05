from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.models.models import BorrowingRecord
from app.models.settings import get_db

borrow_router = APIRouter(prefix="/borrow_record", tags=["Borrow Record"])


@borrow_router.get(path="/")
def get_borrow_record(db: Session = Depends(get_db)):
    borrow_query = select(BorrowingRecord)
    borrow_data = db.exec(borrow_query).all()
    return borrow_data
