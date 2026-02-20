from pydantic import BaseModel

class BookCreate(BaseModel):
    title:str
    author:str
    price:float
    stock:int
    image_url:str
    

class BookUpdate(BookCreate):
    pass
    

class BookResponse(BookCreate):
    id:int
    class Config:
        from_attribute=True