
from fastapi import FastAPI

from app.api.routes import router
from app.core.config import get_settings


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="An Agentic AI Data Intelligence Platform"
)


app.include_router(
    router,
    prefix="/api/v1"
)


@app.get("/")
def root():

    return {
        "message": "Welcome to DataMind AI",
        "documentation": "/docs"
    }
