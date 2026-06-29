from pydantic import BaseModel
from typing import List, Optional

class ReviewInput(BaseModel):
    review_text: str
    source: str = "manual"

class AnalysisResult(BaseModel):
    sentiment: str
    confidence: float
    keywords: List[str]
    summary: str
    needs_verification: bool = False
