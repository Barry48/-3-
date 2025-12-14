from fastapi import FastAPI, HTTPException
from typing import List
import database
import models

app = FastAPI(title="AI Books API")

@app.get("/")
def read_root():
    """回傳歡迎訊息。"""
    return {"message": "AI Books API"}

@app.get("/books", response_model=List[models.BookResponse])
def read_books(skip: int = 0, limit: int = 10):
    """
    取得書籍列表（支援分頁）。
    
    參數:
        skip (int): 跳過的筆數。
        limit (int): 回傳的筆數。
    """
    books = database.get_all_books(skip=skip, limit=limit)
    return books

@app.get("/books/{book_id}", response_model=models.BookResponse)
def read_book(book_id: int):
    """
    透過 ID 取得特定書籍。
    
    參數:
        book_id (int): 書籍 ID。
    """
    book = database.get_book_by_id(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.post("/books", response_model=models.BookResponse, status_code=201)
def create_book(book: models.BookCreate):
    """
    建立新書籍。
    """
    # 驗證：必須提供標題、作者與價格
    if not book.title or not book.author or book.price is None:
        raise HTTPException(
            status_code=422,
            detail="Title, author, and price are required"
        )

    new_id = database.create_book(
        title=book.title,
        author=book.author,
        publisher=book.publisher,
        price=book.price,
        publish_date=book.publish_date,
        isbn=book.isbn,
        cover_url=book.cover_url
    )
    
    return database.get_book_by_id(new_id)

@app.put("/books/{book_id}", response_model=models.BookResponse)
def update_book(book_id: int, book: models.BookCreate):
    """
    更新現有書籍。
    """
    # 驗證：完整更新須提供標題、作者與價格
    if book.title is None or book.author is None or book.price is None:
        raise HTTPException(
            status_code=422,
            detail="Title, author, and price are required"
        )

    success = database.update_book(
        book_id=book_id,
        title=book.title,
        author=book.author,
        publisher=book.publisher,
        price=book.price,
        publish_date=book.publish_date,
        isbn=book.isbn,
        cover_url=book.cover_url
    )
    
    if not success:
        raise HTTPException(status_code=404, detail="Book not found")
        
    return database.get_book_by_id(book_id)

@app.delete("/books/{book_id}", status_code=204)
def delete_book(book_id: int):
    """
    透過 ID 刪除書籍。
    """
    success = database.delete_book(book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Book not found")
    return
