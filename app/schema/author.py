import datetime
from pydantic import BaseModel

class CreateAuthor(BaseModel):
    full_name: str
    birth_date: datetime.date

class UpdateAuthor(CreateAuthor):
    pass