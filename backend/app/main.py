from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

app = FastAPI(
    title = settings.APP_NAME,
    version = settings.APP_VERSION,
    description = "AI-Powered Data Analysis Platform"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins = [
        settings.FRONTEND_URL,
        "http://localhost:8501"
    ],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

@app.get("/")
def home():

    return {
        "message" : "Welcome To DataMind-AI",
        "application" : settings.APP_NAME,
        "version" : settings.APP_VERSION,
        "status" : "Running"
    }

@app.get("/health")
def health_check():

    return {
        "status" : "healthy",
        "service" : "DataMind AI Backend"
    }