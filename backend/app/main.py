from fastapi import FastAPI

from app.api.routes import router
from app.api.export import router as export_router
from app.auth.auth import router as auth_router


app = FastAPI(
    title="DeepResearch AI",
    description="Multi-Agent Research Assistant",
    version="1.0.0"
)


app.include_router(router)
app.include_router(export_router)
app.include_router(auth_router)