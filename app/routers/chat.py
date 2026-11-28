from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatRequest
from app.services.llm_service import generate_response
from app.services.model_services import is_model_supported
import openai
import anthropic

router=APIRouter()

@router.post("/chat")
def chat(data:ChatRequest):
   if not is_model_supported(data.provider,data.model):
       raise HTTPException(
           status_code=400,
           detail="Model is not supported by the selected provider"

       )
   messages=[
       {"role":"system","content":"You are a helpful assistant"},
       {"role":"user","content":data.message}
   ]
   try:
       reply=generate_response(
           messages,data.model,data.provider
       )
       return {"reply":reply}
   except(openai.AuthenticationError,anthropic.AuthenticationError):
       raise HTTPException(
           status_code=503,
           detail="AI provider authentication failed."
       )
   except(openai.APIConnectionError,anthropic.APIError):
       raise HTTPException(
           status_code=503,
           detail="Could not connect to AI provider."

       )
   except Exception:
       raise HTTPException(
           status_code=500,
           detail="An unexpected error occured."
       )