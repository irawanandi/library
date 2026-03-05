from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.models.models import Member
from app.models.schema import MemberResponse
from app.models.settings import get_db

member_router = APIRouter(prefix="/member", tags=["Member"])


@member_router.get(path="/")
def get_member(db: Session = Depends(get_db)):
    member_query = select(Member)
    data_member = db.exec(member_query).all()
    return data_member


@member_router.get(path="/{member_id}", response_model=MemberResponse)
def get_member_by_id(member_id: int, db: Session = Depends(get_db)):
    member = db.get(Member, member_id)
    
    # HTTPException digunakan untuk passing None, karena member union antara Member dan None
    if member is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Member tidak ditemukan"
        )
    
    if member.has_active_borrow:
        print(f"{member.name} masih punya pinjaman aktif")

    return member
