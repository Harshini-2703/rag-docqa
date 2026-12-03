from fastapi import FastAPI
from .database import engine, Base
from . import models
from .routers import auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="RAG Doc Q&A")
app.include_router(auth.router)


@app.get("/")
def root():
    return {"message": "RAG Doc Q&A API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}