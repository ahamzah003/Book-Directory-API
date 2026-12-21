from fastapi import FastAPI, Response, HTTPException

app = FastAPI()

@app.get('/')
def welcome():
    return {"message": "Welcome!"}


@app.get('/health')
def get_status(response: Response):
    return {"API status": response.status_code}

@app.get('/books')
def get_status():
    books = [
        {
        "title": "Introduction to Algorithms",
        "author": "Thomas H. Cormen",
        "publication_year": 2009
        },
        {
        "title": "Engineering Mechanics: Statics",
        "author": "Russell C. Hibbeler",
        "publication_year": 2015
        },
        {
        "title": "Fundamentals of Thermodynamics",
        "author": "Claus Borgnakke",
        "publication_year": 2019
        },
        {
        "title": "Electrical Engineering: Principles and Applications",
        "author": "Allan R. Hambley",
        "publication_year": 2017
        }
    ]
    return {"books": books}

@app.get('/books/{book_title}')
def get_status(book_title):
    books = [
        {
        "title": "Introduction to Algorithms",
        "author": "Thomas H. Cormen",
        "publication_year": 2009
        },
        {
        "title": "Engineering Mechanics: Statics",
        "author": "Russell C. Hibbeler",
        "publication_year": 2015
        },
        {
        "title": "Fundamentals of Thermodynamics",
        "author": "Claus Borgnakke",
        "publication_year": 2019
        },
        {
        "title": "Electrical Engineering: Principles and Applications",
        "author": "Allan R. Hambley",
        "publication_year": 2017
        }
    ]

    for book in books:
        title = book.get("title", None)

        if title.lower() == book_title.lower():
            return {"book_title": book}

    raise HTTPException(
            status_code=404,
            detail="Book title not found"
        )

    