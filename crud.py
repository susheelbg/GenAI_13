from fastapi import FastAPI
from fastapi import status
from fastapi.exceptions import HTTPException
from pydantic import BaseModel

books=[{
    'id':1,
    'title':"The Great Gatsby",
    'author':"F. Scott Fitzgerald",
    'year':1925
},
{
    'id':2,
    'title':"To Kill a Mockingbird",
    'author':"Harper Lee",
    'year':1960
},
{
    'id':3,
    'title':"1984",
    'author':"George Orwell",
    'year':1948
},
{
    'id':4,
    'title':"Brave New World",
    'author':"Aldous Huxley",
    'year':1932
}]

app=FastAPI()

@app.get('/book')
def get_book():
    return books

@app.get('/book/{id}')
def get_book_by_id(id:int):
    for book in books:
        if book['id']==id:
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='book not found')    

class Book(BaseModel):
    id:int
    title:str   
    author:str
    year:int

@app.post('/book', status_code=status.HTTP_201_CREATED)
def add_book(book: Book):

    for b in books:
        if b['id'] == book.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail='Book ID already exists'
            )

    new_book = book.model_dump()
    books.append(new_book)

    return new_book  

class Bookupdate(BaseModel):
      title:str   
      author:str
      year:int

@app.put('/book/{id}')
def update_book(id:int, book:Bookupdate):
    for b in books:
        if b['id']==id:
            b['title']=book.title
            b['author']=book.author
            b['year']=book.year
            return b
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='book not found')

@app.delete('/book/{id}')
def delete_book(id:int):    
    for b in books:
        if b['id']==id:
            books.remove(b)
            return {'message':'book deleted successfully'}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='book not found')

