from sqlalchemy import Column,Integer,String
from app.core.database import Base

class Book(Base):
    __tablename__="books"

    id=Column(Integer,primary_key=True)
    title=Column(String)
    author=Column(String)
    price=Column(Integer)
    stock=Column(Integer)
    image_url=Column(String)