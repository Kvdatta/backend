from fastapi import APIRouter
from pydantic import BaseModel
import openai
import os
from dotenv import load_dotenv
from app.rag.retriever import load_documents, build_vectorstore, retrieve_context
from app.models.chat import ChatLog
from app.crm.database import db

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

router = APIRouter()

class ChatInput(BaseModel):
    user_id: str
    message: str

docs = load_documents()
vectorstore = build_vectorstore(docs)

@router.post("/chat")
async def chat_with_user(input: ChatInput):
    if vectorstore is None:
        return {"error": "No documents available for RAG. Please upload .txt files first."}

    user_query = input.message
    context = retrieve_context(vectorstore, user_query)

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": f"Use the following context:\n{context}"},
            {"role": "user", "content": user_query}
        ]
    )
    reply = response["choices"][0]["message"]["content"]

    chat_log = ChatLog(
        user_id=input.user_id,
        message=user_query,
        response=reply,
        context=context
    )
    db.conversations.insert_one(chat_log.dict())

    return {"user_id": input.user_id, "response": reply, "context_used": context}
