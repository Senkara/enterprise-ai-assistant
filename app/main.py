from app.routers.chat import router as chat_router
from fastapi import FastAPI
from app.routers.models import router as models_router

app=FastAPI(
    title="Enterprise AI assistant",
    version="0.1.0"
)
app.include_router(chat_router)
app.include_router(models_router)
@app.get("/")
def home():
    return {"message":"Enterprise AI assistant API"}