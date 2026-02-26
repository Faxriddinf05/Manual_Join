from fastapi import APIRouter, Depends
from app.database.connection import get_db
from app.model.author import Author
from app.schema.author import CreateAuthor, UpdateAuthor
from sqlalchemy import select

author_router = APIRouter(tags=["Author"], prefix="/author")

@author_router.get('/')
def get_author(db = Depends(get_db)):
    return db.execute(select(Author)).scalars().all()


@author_router.post('/')
def post_author(data:CreateAuthor, db = Depends(get_db)):
    new_author = Author(
        full_name = data.full_name,
        birth_date = data.birth_date
    )
    db.add(new_author)
    db.commit()
    return "Added !"


@author_router.put('/')
def update_author(id_author:int, data:UpdateAuthor, db = Depends(get_db)):
    author = db.execute(select(Author).where(Author.id==id_author)).scalars().first()
    author.full_name = data.full_name
    author.birth_date = data.birth_date
    db.commit()
    return "Changed"


@author_router.delete('/')
def delete_author(id_author:int, db = Depends(get_db)):
    author = db.execute(select(Author).where(Author.id==id_author)).scalars().first()
    db.delete(author)
    db.commit()
    return "Uncharged"

