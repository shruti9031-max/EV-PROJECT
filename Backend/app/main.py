
from fastapi import FastAPI

from app.api.v1.endpoints.auth import router as auth_router


app = FastAPI(
    title="EVCSBA Authentication API",
    description="Authentication services for EV Charging Station Locator & Slot Booking Application",
    version="1.0.0"
)


app.include_router(
    auth_router,
    prefix="/api/v1"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to EVCSBA Authentication API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
