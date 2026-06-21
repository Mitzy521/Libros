import strawberry
from typing import List
import crud
from . import base_datos
from . import schemas

@strawberry.type
class BookType:
    id: int
    titulo: str
    autor: str
    publicacion: int

@strawberry.type
class Query:
    @strawberry.field
    def get_books(self) -> List[BookType]:
        db = next(base_datos.get_db())
        return crud.get_books(db)

@strawberry.type
class Mutation:
    @strawberry.mutation
    def create_book(self, titulo: str, autor: str, publicacion: int) -> BookType:
        db = next(base_datos.get_db())
        book_data = schemas.BookCreate(titulo=titulo, autor=autor, publicacion=publicacion)
        return crud.create_book(db=db, book=book_data)

schema = strawberry.Schema(query=Query, mutation=Mutation)