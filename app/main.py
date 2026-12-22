from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="ResearchFlow AI",
    description="Enterprise AI Research and Intelligence Platform",
    version="1.0.0"
)

@app.get("/")
def root():

    return {
        "message": "Welcome to ResearchFlow AI",
        "status": "running"
    }

@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }

app.include_router(
    router,
    prefix="/api/v1",
    tags=["AI Chat"]
)