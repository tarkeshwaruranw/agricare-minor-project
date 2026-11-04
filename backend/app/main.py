import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.history import router as history_router
from app.api.routes.prediction import router as prediction_router


app = FastAPI(
    title="AgriCare API",
    description="Plant Disease Detection using ResNet18",
    version="1.0.0"
)

frontend_origin = os.getenv("FRONTEND_ORIGIN", "").rstrip("/")

allowed_origins = ["http://localhost:5173"]

if frontend_origin:
    allowed_origins.append(frontend_origin)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AgriCare API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model": "ResNet18"
    }


app.include_router(
    prediction_router,
    prefix="/api",
    tags=["Disease Detection"]
)

app.include_router(
    history_router,
    prefix="/api",
    tags=["Scan History"]
)
