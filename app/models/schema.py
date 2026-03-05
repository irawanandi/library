from pydantic import BaseModel


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    isbn: str
    is_available: bool

    class Config:
        from_attributes = True


class MemberResponse(BaseModel):
    id: int
    name: str
    email: str
    has_active_borrow: bool

    class Config:
        from_attributes = True
