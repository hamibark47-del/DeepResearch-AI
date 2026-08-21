from fastapi import APIRouter
from pydantic import BaseModel

from app.services.export_service import export_service

router = APIRouter(
    prefix="/export",
    tags=["Export"]
)


class ExportRequest(BaseModel):
    topic: str
    report: dict


@router.post("/")
async def export_report(request: ExportRequest):

    file_path = export_service.export_markdown(
        topic=request.topic,
        report=request.report
    )

    return {
        "message": "Report exported successfully",
        "file": file_path
    }