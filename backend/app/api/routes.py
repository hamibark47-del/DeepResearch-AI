from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def home():
    return {
        "message": "Welcome to DeepResearch AI",
        "status": "running"
    }

@router.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }