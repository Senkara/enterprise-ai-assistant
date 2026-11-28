from pydantic import BaseModel
from typing import Literal

class ChatRequest(BaseModel):
    message:str
    model: str= "gpt-4o-mini"
    provider: Literal["openai","anthropic"]="openai"
    conversation_id:str |None=None