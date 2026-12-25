from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import text
from pydantic import BaseModel
from database import get_db

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    result = db.execute(
        text("SELECT * FROM users WHERE username = :u AND password = :p"),
        {"u": data.username, "p": data.password}
    ).fetchone()

    if result:
        return {"success": True, "username": data.username, "role": result.role}
    else:
        raise HTTPException(status_code=401, detail="Invalid username or password")