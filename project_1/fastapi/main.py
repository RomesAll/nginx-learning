from fastapi import FastAPI, Header, Request
import uvicorn

app = FastAPI()

@app.get("/api/v1/")
def hello_world(request: Request):
    return {'hello': 'world', 'request': request.headers}

@app.get('/api/v2/item')
def item():
    return {'item': 'item'}

@app.get("/api/v2/header")
def header(request: Request, secret_code: str | None = Header(default=None)):
    return {"Secret-Code": secret_code, 'request': request.headers}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)