import datetime

from pydantic import BaseModel

from domain.answer.answer_schema import Answer

class Question(BaseModel):
    id: int
    subject: str
    content: str
    answers: list[Answer] = []
    create_date: datetime.datetime

    class Config:
        orm_mode = True