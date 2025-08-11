from fastapi import FastAPI
from app.api import chat, crm, upload

app = FastAPI()

app.include_router(chat.router)
app.include_router(crm.router)
app.include_router(upload.router)

@app.get("/")
def root():
    return {"message": "Multi-Agent Chatbot API is running"}

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server origin
    allow_credentials=True,
    allow_methods=["*"],  # Important for POST, OPTIONS
    allow_headers=["*"],
)
