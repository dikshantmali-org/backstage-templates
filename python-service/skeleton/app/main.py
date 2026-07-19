# templates/python-service/skeleton/app/main.py
from fastapi import FastAPI

app = FastAPI(title="${{ values.name }}")

@app.get("/")
def read_root():
    return {"service": "${{ values.name }}", "status": "ok"}

@app.get("/healthz")
def health():
    return {"status": "healthy"}

