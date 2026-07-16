from pydantic import BaseModel
from typing import List


class ResearchRequest(BaseModel):
    topic: str


class ResearchResponse(BaseModel):
    topic: str
    plan: List[str]
    research: str
    summary: str