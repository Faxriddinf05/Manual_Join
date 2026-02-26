from fastapi import APIRouter, Depends
from sqlalchemy.orm import session
from sqlalchemy import select

from app.database.connection import get_db
from app.model.author import Author
from app.model.books import Books
from app.schema.books import CreateBook, UpdateBook

book_router = APIRouter(tags=['Books'], prefix='/books')


@book_router.get('/')
def get_books(db = Depends(get_db)):
    result = select(
        Books.id,
        Books.title,
        Books.price,
        Author.full_name,
        Author.birth_date
        ).join(Author, Books.author_id == Author.id)
    return db.execute(result).mappings().all()



@book_router.post('/')
def add_books(data:CreateBook, db = Depends(get_db)):
    new_book = Books(
        title = data.title,
        price = data.price,
        author_id = data.author_id
    )
    db.add(new_book)
    db.commit()
    return "Added"


@book_router.put('/')
def edit_books(id_book:int, data:UpdateBook, db = Depends(get_db)):
    book = db.execute(select(Books).where(Books.id == id_book)).scalars().first()
    book.title = data.title
    book.price = data.price
    book.author_id = data.author_id
    db.commit()
    return "Edited"


@book_router.delete('/')
def remove_book(id_book:int, db = Depends(get_db)):
    book = db.execute(select(Books).where(Books.id == id_book)).scalars().first()
    db.delete(book)
    db.commit()
    return "Removed"