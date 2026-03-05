from datetime import date, timedelta
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from sqlmodel import Session, select
from app.models.models import Book, Member, BorrowingRecord
from app.models.settings import engine


def seed_data():
    with Session(bind=engine) as session:
        existing_books = session.exec(select(Book)).first()
        if existing_books:
            print("Data already exists! Skipping seeding.")
            return

        books_data = [
            {"title": "1984", "author": "George Orwell", "isbn": "978-0451524935"},
            {"title": "To Kill a Mockingbird", "author": "Harper Lee", "isbn": "978-0061120084"},
            {"title": "Pride and Prejudice", "author": "Jane Austen", "isbn": "978-0141439518"},
            {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "isbn": "978-0743273565"},
            {"title": "One Hundred Years of Solitude", "author": "Gabriel García Márquez", "isbn": "978-0060883287"},
            {"title": "The Catcher in the Rye", "author": "J.D. Salinger", "isbn": "978-0316769488"},
            {"title": "Animal Farm", "author": "George Orwell", "isbn": "978-0452284244"},
            {"title": "The Lord of the Rings", "author": "J.R.R. Tolkien", "isbn": "978-0618640157"},
            {"title": "Harry Potter and the Sorcerer's Stone", "author": "J.K. Rowling", "isbn": "978-0590353427"},
            {"title": "The Hobbit", "author": "J.R.R. Tolkien", "isbn": "978-0547928227"},
            {"title": "Brave New World", "author": "Aldous Huxley", "isbn": "978-0060850524"},
            {"title": "The Alchemist", "author": "Paulo Coelho", "isbn": "978-0062315007"},
            {"title": "Crime and Punishment", "author": "Fyodor Dostoevsky", "isbn": "978-0143058144"},
            {"title": "The Brothers Karamazov", "author": "Fyodor Dostoevsky", "isbn": "978-0374528379"},
            {"title": "Jane Eyre", "author": "Charlotte Brontë", "isbn": "978-0141441146"},
        ]

        books = [Book(**data) for data in books_data]
        session.add_all(books)
        session.commit()

        for book in books:
            session.refresh(book)

        members_data = [
            {"name": "John Smith", "email": "john.smith@email.com"},
            {"name": "Sarah Johnson", "email": "sarah.j@email.com"},
            {"name": "Michael Brown", "email": "michael.b@email.com"},
            {"name": "Emily Davis", "email": "emily.d@email.com"},
            {"name": "David Wilson", "email": "david.w@email.com"},
            {"name": "Jessica Martinez", "email": "jess.m@email.com"},
            {"name": "Robert Taylor", "email": "robert.t@email.com"},
            {"name": "Amanda Anderson", "email": "amanda.a@email.com"},
        ]

        members = [Member(**data) for data in members_data]
        session.add_all(members)
        session.commit()

        for member in members:
            session.refresh(member)

        today = date.today()
        borrowing_records = [
            BorrowingRecord(
                book_id=books[0].id,
                member_id=members[0].id,
                borrow_date=today - timedelta(days=30),
                return_date=today - timedelta(days=15),
            ),
            BorrowingRecord(
                book_id=books[1].id,
                member_id=members[1].id,
                borrow_date=today - timedelta(days=20),
                return_date=today - timedelta(days=5),
            ),
            BorrowingRecord(
                book_id=books[2].id,
                member_id=members[2].id,
                borrow_date=today - timedelta(days=10),
                return_date=today,
            ),
            BorrowingRecord(
                book_id=books[3].id,
                member_id=members[3].id,
                borrow_date=today - timedelta(days=5),
                return_date=None,
            ),
            BorrowingRecord(
                book_id=books[4].id,
                member_id=members[4].id,
                borrow_date=today - timedelta(days=15),
                return_date=today - timedelta(days=2),
            ),
            BorrowingRecord(
                book_id=books[5].id,
                member_id=members[5].id,
                borrow_date=today - timedelta(days=7),
                return_date=None,
            ),
            BorrowingRecord(
                book_id=books[6].id,
                member_id=members[6].id,
                borrow_date=today - timedelta(days=25),
                return_date=today - timedelta(days=10),
            ),
            BorrowingRecord(
                book_id=books[7].id,
                member_id=members[7].id,
                borrow_date=today - timedelta(days=3),
                return_date=None,
            ),
            BorrowingRecord(
                book_id=books[8].id,
                member_id=members[0].id,
                borrow_date=today - timedelta(days=2),
                return_date=None,
            ),
            BorrowingRecord(
                book_id=books[9].id,
                member_id=members[1].id,
                borrow_date=today - timedelta(days=1),
                return_date=None,
            ),
        ]

        session.add_all(borrowing_records)
        session.commit()

        print(f"Seeded {len(books)} books, {len(members)} members, and {len(borrowing_records)} borrowing records!")


if __name__ == "__main__":
    seed_data()
