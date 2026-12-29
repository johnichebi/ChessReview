from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def fetch():
    pass