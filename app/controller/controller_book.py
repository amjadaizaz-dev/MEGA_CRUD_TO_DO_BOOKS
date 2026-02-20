from sqlalchemy.orm import Session
from app.schemas.schemas_book import BookCreate,BookUpdate
from app.services.services_book import get_book,create_book,update_book,remove_book,save_book_with_image


def add_book(db:Session,book:BookCreate):
    return create_book(db,book)
    
def list_book(db:Session):
    return get_book(db)

def modify_book(db:Session,book_id:int,book:BookUpdate):
    update_data_dict = book.model_dump(exclude_unset=True)
    return update_book(db,book_id,update_data_dict)
def delete_book(db:Session,book_id:int):
    return remove_book(db,book_id)


def create_new_book(db: Session, title: str, author: str,price:float,stock:int, image: any):
    return save_book_with_image(db, title, author,price,stock,image)