import sqlite3
from datetime import datetime

DATABASE_NAME = "bokelai.db"

def get_db_connection() -> sqlite3.Connection:
    """
    建立並回傳 SQLite 資料庫連線。
    設定 row_factory 為 sqlite3.Row 以便像字典一樣存取。
    """
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row
    return conn



def get_all_books(skip: int, limit: int) -> list[dict]:
    """
    取得書籍列表（支援分頁）。

    參數:
        skip (int): 跳過的筆數 (OFFSET)。
        limit (int): 回傳的最大筆數 (LIMIT)。

    回傳:
        list[dict]: 書籍字典列表。
    """
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books LIMIT ? OFFSET ?", (limit, skip))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()

def get_book_by_id(book_id: int) -> dict | None:
    """
    透過 ID 取得單一書籍。

    參數:
        book_id (int): 書籍 ID。

    回傳:
        dict | None: 若找到則回傳書籍字典，否則回傳 None。
    """
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()

def create_book(
    title: str,
    author: str,
    publisher: str | None,
    price: int,
    publish_date: str | None,
    isbn: str | None,
    cover_url: str | None,
) -> int:
    """
    在資料庫中建立新書籍記錄。

    參數:
        title (str): 書名。
        author (str): 作者。
        publisher (str | None): 出版社。
        price (int): 價格。
        publish_date (str | None): 出版日期。
        isbn (str | None): ISBN 號碼。
        cover_url (str | None): 封面圖片網址。

    回傳:
        int: 新建立書籍的 ID。
    """
    created_at = datetime.now().isoformat()
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO books (title, author, publisher, price, publish_date, isbn, cover_url, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (title, author, publisher, price, publish_date, isbn, cover_url, created_at)
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()

def update_book(
    book_id: int,
    title: str,
    author: str,
    publisher: str | None,
    price: int,
    publish_date: str | None,
    isbn: str | None,
    cover_url: str | None,
) -> bool:
    """
    更新現有的書籍記錄。

    參數:
        book_id (int): 要更新的書籍 ID。
        title (str): 新書名。
        author (str): 新作者。
        publisher (str | None): 新出版社。
        price (int): 新價格。
        publish_date (str | None): 新出版日期。
        isbn (str | None): 新 ISBN。
        cover_url (str | None): 新封面網址。

    回傳:
        bool: 若找到書籍並更新成功回傳 True，否則回傳 False。
    """
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            UPDATE books
            SET title = ?, author = ?, publisher = ?, price = ?, publish_date = ?, isbn = ?, cover_url = ?
            WHERE id = ?
            """,
            (title, author, publisher, price, publish_date, isbn, cover_url, book_id)
        )
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()

def delete_book(book_id: int) -> bool:
    """
    透過 ID 刪除書籍記錄。

    參數:
        book_id (int): 要刪除的書籍 ID。

    回傳:
        bool: 若找到書籍並刪除成功回傳 True，否則回傳 False。
    """
    conn = get_db_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
        conn.commit()
        return cursor.rowcount > 0
    finally:
        conn.close()
