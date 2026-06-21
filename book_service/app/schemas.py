from pydantic import BaseModel

class BookBase(BaseModel):
    titulo: str
    autor: str
    publicacion: int

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: int

    class Config:
        from_attributes = True