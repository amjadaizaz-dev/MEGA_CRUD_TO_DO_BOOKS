from sqlalchemy.orm import Session
from app.schemas.schemas_book import BookCreate,BookUpdate
from app.models.model_book import Book
import os
import shutil
from app.models.model_book import Book

def create_book(db:Session,book:BookCreate):
    new_book=Book(**book.dict())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book


def update_book(db:Session,book_id:int,book_data: dict):
    db_book=db.query(Book).filter(Book.id==book_id).first()
    if db_book:
        for key,value in book_data.items():
            setattr(db_book,key,value)


        db.commit()
        db.refresh(db_book)
    return db_book

def get_book(db:Session):
    return db.query(Book).all()
def remove_book(db:Session,book_id:int):
    db_book=db.query(Book).filter(Book.id==book_id).first()
    if db_book:
        db.delete(db_book)
        db.commit()
        return True
    return False

def save_book_with_image(db: Session, title: str, author: str,price:float,stock:int, image: any):
    # 1. Logic for folder
    os.makedirs("static/images", exist_ok=True)
    file_path = f"static/images/{image.filename}"
    
    # 2. Logic for saving file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)
    
    # 3. Logic for database
    new_book = Book(title=title, author=author,price=price,stock=stock, image_url=file_path)
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book