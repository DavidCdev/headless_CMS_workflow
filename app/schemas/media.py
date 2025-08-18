from pydantic import BaseModel

class MediaOut(BaseModel):
    id: int
    filename: str
    url: str
    uploaded_by: int

    class Config:
        orm_mode = True

