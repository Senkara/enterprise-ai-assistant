from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatRequest
from app.services.llm_service import generate_response,stream_response
from app.services.model_services import is_model_supported
import openai
import anthropic
from fastapi.responses import StreamingResponse
from app.services.conversation_service import(
create_conversation,
conversation_exists,
add_message,
get_history
)

router=APIRouter()

@router.post("/chat")
def chat(data:ChatRequest):
   if not is_model_supported(data.provider,data.model):
       raise HTTPException(
           status_code=400,
           detail="Model is not supported by the selected provider"

       )
   conversation_id=data.conversation_id
   if conversation_id is None:
       conversation_id=create_conversation()
   elif not conversation_exists(conversation_id):
       raise HTTPException(
           status_code=404,
           detail="Conversation not found."
       )
   messages=[
       {"role":"system","content":"You are a helpful assistant"},

   ]
   messages.extend(get_history(conversation_id))
   messages.append({
       "role":"user",
       "content":data.message
   })
   try:
       reply=generate_response(
           messages,data.model,data.provider
       )
       add_message(conversation_id,"user",data.message)
       add_message(conversation_id,"assistant",reply)

       return {"reply":reply,
               "conversation_id":conversation_id}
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


@router.post("/chat/stream")
def chat_stream(data: ChatRequest):

    if not is_model_supported(data.provider, data.model):
        raise HTTPException(
            status_code=400,
            detail="Model is not supported by the selected provider."
        )

    conversation_id = data.conversation_id

    if conversation_id is None:
        conversation_id = create_conversation()

    elif not conversation_exists(conversation_id):
        raise HTTPException(
            status_code=404,
            detail="Conversation not found."
        )

    messages = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]

    messages.extend(get_history(conversation_id))

    messages.append({
        "role": "user",
        "content": data.message
    })

    def generate():
        full_response = ""

        try:
            for part in stream_response(
                    messages, data.model, data.provider
            ):
                full_response += part
                yield part

            add_message(conversation_id, "user", data.message)
            add_message(conversation_id, "assistant", full_response)

        except Exception:
            yield "\n[Error: AI response could not be completed.]"

    return StreamingResponse(
        generate(),
        media_type="text/plain",
        headers={"X-Conversation-ID": conversation_id}
    )