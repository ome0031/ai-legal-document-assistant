from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Legal Document Assistant",
    description="AI-powered legal document analysis and contract assistant",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def hello():
    return {"message": "Hello to AI Legal Document Assistant"}


@app.get("/running")
def run_check():
    return {"status": "running", "application": "AI Legal Document Assistant"}
