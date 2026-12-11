from fastapi import Body, FastAPI
app = FastAPI()
BOOKS = [
    {"title": "Python Basics", "author": "John", "category": "programming"},
    {"title": "Learn Java", "author": "David", "category": "programming"},
    {"title": "World History", "author": "Smith", "category": "history"},
    {"title": "Physics 101", "author": "John", "category": "science"},
    {"title": "Advanced Python", "author": "John", "category": "programming"}
]

# task 1 to get all the books 
@app.get("/books")
async def read_all_books():
    return BOOKS

#task 2 to get a particular book 
@app.get("/books/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book

#task 3   filter by category 
@app.get("/books/")
async def read_category_by_query(category:str):
    books_to_return = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

#task4   filter the books by author 
@app.get("/books/byauthor/")
async def read_by_author(author:str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold()==author.casefold():
            books_to_return.append(book)
    return books_to_return

#task 5 Filter by author AND category
async def read_by_author_category(author:str , category:str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == author.casefold() and \
        book.get('category').casefold() == category.casefold():
         books_to_return.append(book)   
    return books_to_return

#task 6  Add a new book
@app.post("/book/create_book")
async def create_book(new_book = Body()):
    BOOKS.append(new_book)

#task 7 update the data 
@app.put("/book/update_book")
async def update_book(update_book = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == update_book.casefold():
            BOOKS[i] = update_book

#task 8 to delete the record 
@app.delete("/book/delete_book/{book_title}")
async def delete_book(book_title:str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break

        
