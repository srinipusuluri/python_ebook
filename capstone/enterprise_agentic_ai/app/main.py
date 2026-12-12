from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Enterprise Agentic AI Capstone")

class AnalysisRequest(BaseModel):
    customer_id: str
    question: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
def analyze(request: AnalysisRequest):
    # TODO: authenticate caller, authorize customer access,
    # invoke LangGraph workflow, and return cited results.
    return {
        "customer_id": request.customer_id,
        "status": "scaffold",
        "message": "Implement the authorized agent workflow."
    }
