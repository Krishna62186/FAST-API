from fastapi import FastAPI

app  = FastAPI()

## to fetch we use get request
@app.get("/")
def hello():
    return {'message' : 'hello world this is krishna maheshwari'}

@app.get('/about')
def about():
    return {'message' : 'this is human , but the era is of ai'}
