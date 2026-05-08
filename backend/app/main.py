from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, chat
from app.db.session import engine, Base

# Automatically create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="MindMate: AI Wellness Platform")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # The wildcard allows ANY frontend
    allow_credentials=False, # Note: credentials must be False if using "*"
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(chat.router)

@app.get("/")
def read_root():
    return {"message": "MindMate API is Online"}