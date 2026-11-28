from fastapi import APIRouter, HTTPException

from app.services.conversation_service import (
    conversation_exists,
    get_history,
    delete_conversation
)
router =APIRouter()
@router.get("/conversations/{conversation_id}")
def get_conversation(conversation_id:str):
    if not conversation_exists(conversation_id):
        raise HTTPException(status_code=404,
                            detail="Conversation not found")
    return {"conversation_id":conversation_id,
            "message":get_history(conversation_id)}
@router.delete("/conversations/{conversation_id}")
def remove_conversation(conversation_id:str):
    if not conversation_exists(conversation_id):
        raise HTTPException(status_code=404,
                            detail="Conversation not found")
    delete_conversation(conversation_id)
    return{"message":"Conversation deleted successfully"}