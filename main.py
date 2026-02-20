from fastapi import FastAPI
from app.core.database import Base,engine
from app.route.route_book import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="BOOK CRUD")
app.include_router(router)
@app.get("/")
def root():
    return{"Message":"API is working!"}