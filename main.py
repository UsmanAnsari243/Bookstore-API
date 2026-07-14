from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from db import Base, engine, create_table, get_db
from models import Book  # import your model so SQLAlchemy knows about it
import services, models, schema

create_table()

app = FastAPI()

@app.get('/books', response_model=list[schema.Book])
def get_all_books(db: Session = Depends(get_db)):
    return services.get_books(db)

@app.post('/create', response_model=schema.Book)
def create_new_book(book: schema.BookCreate, db: Session = Depends(get_db)):
    return services.create_book(db, book)

@app.get('/book/{id}', response_model=schema.Book)
def get_book_by_id(id: int, db: Session = Depends(get_db)):
    book_queryset = services.get_book(db,id)

    if book_queryset:
        return book_queryset
    raise HTTPException(status_code=404, detail="Book not found.")

@app.put('/update/{id}', response_model=schema.Book)
def update_book(id: int, book: schema.BookCreate, db: Session = Depends(get_db)):
    db_update = services.update_book(db,id,book)

    if not db_update:
        raise HTTPException(status_code=404, detail="Book not found.")
    
    return db_update

@app.delete('/delete/{id}', response_model=schema.Book)
def delete_book(id: int, db: Session = Depends(get_db)):
    delete_entry = services.delete_book(db,id)

    if delete_entry:
        return delete_entry
    raise HTTPException(status_code=404, detail="Book not found.")