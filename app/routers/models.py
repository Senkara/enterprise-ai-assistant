from fastapi import APIRouter
from app.services.model_services import get_supported_models
router=APIRouter()

@router.get("/models")
def get_models():
    return get_supported_models()