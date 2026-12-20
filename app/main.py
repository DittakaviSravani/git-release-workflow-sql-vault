
from fastapi import FastAPI

app = FastAPI(title="PR Quality Gate API")


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/")
def home():
    return {"message": "PR Quality Gate API is running"}
