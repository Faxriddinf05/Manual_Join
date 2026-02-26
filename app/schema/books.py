from pydantic import BaseModel

class CreateBook(BaseModel):
    title: str
    price: int
    author_id: int

class UpdateBook(CreateBook):
    pass