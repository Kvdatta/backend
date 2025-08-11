from pydantic import BaseModel

class ChatLog(BaseModel):
    user_id: str
    message: str
    response: str
    context: str
