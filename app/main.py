from app.router.borrow_record import borrow_router
from app.router.members import member_router
from app.router.books import book_router
from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


@app.get(path="/scalar")
def get_scalar():
    return get_scalar_api_reference(openapi_url=app.openapi_url)

app.include_router(book_router)
app.include_router(member_router)
app.include_router(borrow_router)