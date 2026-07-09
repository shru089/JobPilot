from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
    return {
        "status": "running",
        "service": "JobPilot API",
        "version": "0.1.0"
    }

@router.get("/")
def root():
    return {
        "message": "Welcome to JobPilot API"
    }
