from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Advance", "author": "John",
        "category": "programming", "year": 2021, "is_available": True},
    {"id": 2, "title": "HTML CSS Basic", "author": "Smith",
        "category": "web", "year": 2020, "is_available": False},
    {"id": 3, "title": "MySQL Design", "author": "Alex",
        "category": "database", "year": 2022, "is_available": True},
    {"id": 4, "title": "Network Routing", "author": "David",
        "category": "network", "year": 2019, "is_available": True},
    {"id": 5, "title": "Modern Web", "author": "Jane",
        "category": "web", "year": 2021, "is_available": True},
    {"id": 6, "title": "FastAPI Basic", "author": "Nguyen Van A",
        "category": "web", "year": 2023, "is_available": False}
]


@app.get('/books/statistics')
def get_static_books():
    books_available = [book for book in books if book['is_available'] == True]
    books_borrowed = [book for book in books if book['is_available'] == False]

    return {
        "status": "success",
        "message": "Danh sach thong ke",
        "data": {
            "total_books": len(books),
            "available_books": len(books_available),
            "borrowed_books": len(books_borrowed)
        }
    }


@app.get('/books/categories')
def get_book_categories():
    unique_categories = []

    for book in books:
        if book['category'] not in unique_categories:
            unique_categories.append(book['category'])

    return {
        "status": "success",
        "message": "Danh sach the loai",
        "data": {
            "categories": unique_categories
        }
    }


@app.get('/books/latest')
def get_book_max_year():
    if not books:
        return {
            "status": "fail",
            "message": "No books available"
        }

    max_year = max(book['year'] for book in books)
    book_latest = [book for book in books if book['year'] == max_year]

    return {
        "status": "success",
        "message": "Sach moi nhat",
        "data": book_latest[0]
    }
