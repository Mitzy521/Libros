from sqlalchemy.orm import Session
from . import models
from . import schemas

def get_books(db: Session):
    return db.query(models.Book).all()

def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(titulo=book.titulo, autor=book.autor, publicacion=book.publicacion)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book