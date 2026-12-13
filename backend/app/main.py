
from fastapi import FastAPI

app = FastAPI(
    title="AI Legal Document Assistant",
    description="AI-powered legal document analysis and contract assistant",
    version="1.0.0"
)

@app.get("/")
def hello():
    return {
        "message": "Hello to AI Legal Document Assistant"
    }

@app.get("/running")
def run_check():
    return {
        "status": "running",
        "application": "AI Legal Document Assistant"
    }
