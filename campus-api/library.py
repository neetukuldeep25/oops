
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Store 3 books in a list
books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John",
        "available": True
    },
    {
        "id": 2,
        "title": "Learning SQL",
        "author": "David",
        "available": False
    },
    {
        "id": 3,
        "title": "FastAPI Guide",
        "author": "Alex",
        "available": True
    }
]


# Model for creating a new book
class BookCreate(BaseModel):
    id: int
    title: str
    author: str
    available: bool


# API 1: Get all books or filter by availability
@app.get("/books")
def get_books(available: bool | None = None):

    if available is None:
        return books

    result = []

    for book in books:
        if book["available"] == available:
            result.append(book)

    return result


# API 2: Get book statistics
# Keep this route above /books/{book_id}
@app.get("/books/stats")
def get_book_stats():

    total = len(books)

    available_count = 0

    for book in books:
        if book["available"]:
            available_count += 1

    return {
        "total": total,
        "available": available_count
    }


# API 3: Get one book using its ID
@app.get("/books/{book_id}")
def get_book(book_id: int):

    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# API 4: Add a new book
@app.post("/books")
def create_book(new_book: BookCreate):

    for book in books:
        if book["title"].lower() == new_book.title.lower():
            raise HTTPException(
                status_code=400,
                detail="Book title already exists"
            )

    book_data = new_book.model_dump()
    books.append(book_data)

    return {
        "message": "Book added successfully",
        "book": book_data
    }

