# AI Books API

這是一個基於 **FastAPI** 和 **SQLite** 構建的書籍管理系統 RESTful API。它提供了完整的 CRUD（新增、查詢、更新、刪除）功能，適用於管理書籍資訊。

## 功能特色 (Features)

*   **高效能**：基於 FastAPI 框架，非同步處理請求。
*   **資料驗證**：使用 Pydantic 模型進行嚴格的輸入資料驗證。
*   **持久化存儲**：內建 SQLite 資料庫 (`bokelai.db`)，輕量且無需額外設置。
*   **完整文檔**：自動生成 Swagger UI 和 ReDoc API 文件。

## 技術棧 (Tech Stack)

*   **Python 3.12+**
*   **FastAPI**: 現代、快速的 Web 框架。
*   **Uvicorn**: ASGI 伺服器。
*   **SQLite**: 嵌入式關聯式資料庫。
*   **Pydantic**: 資料驗證與設定管理。

## 安裝說明 (Installation)

1.  **複製專案 (Clone Repository)**

    ```bash
    git clone <repository-url>
    cd API
    ```

2.  **建立虛擬環境 (Create Virtual Environment)** (可選但推薦)

    ```bash
    # Windows
    python -m venv .venv
    .\.venv\Scripts\activate

    # macOS/Linux
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **安裝依賴套件 (Install Dependencies)**

    ```bash
    pip install -r requirements.txt
    ```

## 執行應用程式 (Running the App)

使用 Uvicorn 啟動開發伺服器：

```bash
uvicorn main:app --reload
```

或者如果使用虛擬環境：

```bash
# Windows
.\.venv\Scripts\python -m uvicorn main:app --reload
```

伺服器啟動後，預設會在 `http://127.0.0.1:8000` 運行。

![啟動畫面](imgs/start.png)

## API 文件 (Documentation)

啟動伺服器後，您可以訪問以下網址查看自動生成的互動式 API 文件：

*   **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)  
    (推薦使用，可直接在網頁上測試 API)
    ![Swagger UI](imgs/swagger.png)
*   **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
    ![ReDoc](imgs/redoc.png)

## API 端點範例 (API Endpoints)

### 取得書籍列表
*   **GET** `/books`
*   參數: `skip` (分頁起始), `limit` (數量)

### 取得單一書籍
*   **GET** `/books/{book_id}`

### 新增書籍
*   **POST** `/books`
*   Body (JSON):
    ```json
    {
      "title": "Python 程式設計",
      "author": "Guido van Rossum",
      "price": 500
    }
    ```
*   **注意**: `title`, `author`, `price` 為必填欄位。如果不填寫會回傳 `422 Unprocessable Entity`。

### 更新書籍
*   **PUT** `/books/{book_id}`
*   **注意**: 必須提供完整的更新資料 (`title`, `author`, `price` 不可為空)。

### 刪除書籍
*   **DELETE** `/books/{book_id}`

## 測試截圖 (Test Screenshots)

![Postman 測試](imgs/postman_test.png)

## 專案結構 structure

```
.
├── .venv/               # 虛擬環境 (不納入版控)
├── __pycache__/         # Python 快取檔
├── bokelai.db           # SQLite 資料庫檔案
├── database.py          # 資料庫連線與 CRUD 邏輯
├── main.py              # FastAPI 應用入口與路由
├── models.py            # Pydantic 資料模型
├── requirements.txt     # 專案依賴列表
├── .gitignore           # Git 忽略設定
└── README.md            # 專案說明文件
```
