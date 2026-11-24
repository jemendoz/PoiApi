from fastapi import FastAPI, APIRouter
import sqlite3

app = FastAPI()
router = APIRouter(prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Hello World"}

app.include_router(router)
