from fastapi import APIRouter
from app.models.user import User
from app.crm.database import db
from app.models.chat import ChatLog

router = APIRouter(prefix="/crm")

@router.post("/create_user")
def create_user(user: User):
    user_id = db.users.insert_one(user.dict()).inserted_id
    return {"message": "User created", "user_id": str(user_id)}

@router.get("/conversations/{user_id}")
def get_conversations(user_id: str):
    conversations = list(db.conversations.find({"user_id": user_id}, {"_id": 0}))
    return {"conversations": conversations}
