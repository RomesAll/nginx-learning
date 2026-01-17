from fastapi import FastAPI, Header
import uvicorn

app = FastAPI()

@app.get("/")
def hello_world():
    return 'hello world'

@app.get('/item')
def item():
    return {'item': 'item'}

@app.get("/header")
def header(secret_code: str | None = Header(default=None)):
    return {"Secret-Code": secret_code}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)