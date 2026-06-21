from sqlalchemy import Column, Integer, String
from .base_datos import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(255), nullable=False)
    autor = Column(String(255), nullable=False)
    publicacion = Column(Integer)