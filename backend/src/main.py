from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from src.routes.user_routes import router as user_router


app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello! FastApi Word"}

app.include_router(user_router)