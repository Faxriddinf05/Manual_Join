from fastapi import FastAPI
from app.router.author import author_router
from app.router.books import book_router

app = FastAPI(title='Join project', docs_url='/')

app.include_router(author_router)
app.include_router(book_router)