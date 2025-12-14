from pydantic import BaseModel, field_validator

class BookCreate(BaseModel):
    title: str
    author: str
    publisher: str | None = None
    price: int
    publish_date: str | None = None
    isbn: str | None = None
    cover_url: str | None = None

    @field_validator('price')
    @classmethod
    def validate_price(cls, v: int | None) -> int | None:
        if v is not None and v <= 0:
            raise ValueError('Price must be greater than 0')
        return v

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    publisher: str | None
    price: int
    publish_date: str | None
    isbn: str | None
    cover_url: str | None
    created_at: str

    model_config = {
        "from_attributes": True
    }
