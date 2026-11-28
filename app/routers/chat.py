from fastapi import APIRouter
from app.schemas.chat import ChatRequest
from app.services.llm_service import generate_response


router=APIRouter()

@router.post("/chat")
def chat(data:ChatRequest):
    messages=[
        {"role":"system","content":"You are a helpful assistant."},
        {"role":"user","content":data.message}
    ]
    reply=generate_response(messages,data.model)
    return{"reply":reply}