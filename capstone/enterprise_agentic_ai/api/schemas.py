from pydantic import BaseModel

class AnalysisRequest(BaseModel):
    customer_id: str
    question: str

class AnalysisResponse(BaseModel):
    customer_id: str
    answer: str
    sources: list[str]
