from fastapi import APIRouter
from app.services.research_service import perform_research
from app.schemas.research import ResearchRequest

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


@router.post("/research")
async def research(request: ResearchRequest):
    result = await perform_research(request.topic)
    return result