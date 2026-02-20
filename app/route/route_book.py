from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.core.database import Sessionlocal
from app.schemas.schemas_book import BookCreate, BookResponse, BookUpdate
from app.controller.controller_book import add_book, list_book, modify_book, delete_book, create_new_book

router = APIRouter(prefix="/books", tags=["Books"])

def db_get():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(book: BookCreate, db: Session = Depends(db_get)):
    return add_book(db, book)

@router.get("/")
def showbook(db: Session = Depends(db_get)):
    return list_book(db)

@router.put("/{book_id}")
def update_existing_book(book_id: int, book: BookUpdate, db: Session = Depends(db_get)):
    return modify_book(db, book_id, book)

@router.delete("/{book_id}")
def remov_existing_book(book_id: int, db: Session = Depends(db_get)):
    return delete_book(db, book_id)

@router.post("/create-with-image")
def post_book(
    title: str = Form(...),
    author: str = Form(...),
    price: float = Form(...),
    stock: int = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(db_get)
):
    # This calls your controller to handle the logic
    return create_new_book(db, title, author, price, stock, image)


    
