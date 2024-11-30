from pydantic import BaseModel

class ContentIn(BaseModel):
    title: str
    body: str
    locale: str = "en"

class ContentOut(BaseModel):
    id: int
    title: str
    body: str
    status: str
    locale: str
    author_id: int

    class Config:
        orm_mode = True

class TranslationIn(BaseModel):
    content_id: int
    language: str
    translated_body: str

class TranslationOut(BaseModel):
    id: int
    content_id: int
    language: str
    translated_body: str
    status: str

    class Config:
        orm_mode = True
