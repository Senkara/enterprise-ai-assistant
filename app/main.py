from app.routers.chat import router
from fastapi import FastAPI

app=FastAPI(
    title="Enterprise AI assistant",
    version="0.1.0"
)
app.include_router(router)
@app.get("/")
def home():
    return {"message":"Enterprise AI assistant API"}