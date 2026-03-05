from datetime import date

from sqlmodel import Field, Relationship, SQLModel


class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    author: str
    isbn: str = Field(unique=True)

    # borrowin_records memabuat jalur relationship untuk class BorrowingRecord
    # Relationship One to Many - tiap Member dapat meminjam banyak buku
    borrowing_records: list["BorrowingRecord"] = Relationship(back_populates="book")

    # decorator property digunakan agar func bisa dioanggil Book.is_available
    @property
    def is_available(self):
        # jika tidak not any() : jika tidak memiliki record.return_date -> return false
        return not any(record.return_date for record in self.borrowing_records)


class Member(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    email: str = Field(unique=True)

    borrowing_record: list["BorrowingRecord"] = Relationship(back_populates="member")

    @property
    def has_active_borrow(self):
        """True jika member ini SEDANG punya pinjaman buku yang belum dikembalikan"""
        return any(record.return_date is None for record in self.borrowing_record)


class BorrowingRecord(SQLModel, table=True):
    borrow_id: int | None = Field(default=None, primary_key=True)
    book_id: int = Field(default=None, foreign_key="book.id")
    member_id: int = Field(default=None, foreign_key="member.id")
    borrow_date: date
    return_date: date | None = Field(default=None)

    # book dengan anotasi mengambiil class Book(), mengambil atribut "borrowing_records"
    # Banyak Buku akan bisa dipinjam 1 Member(user)
    book: Book = Relationship(back_populates="borrowing_records")
    member: Member = Relationship(back_populates="borrowing_record")
