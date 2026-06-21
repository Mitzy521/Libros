from pydantic import BaseModel

class BookCreate(BaseModel):
    titulo: str
    autor: str
    publicacion: int

    class Config:
        orm_mode = True