from fastapi import APIRouter
import os

router = APIRouter()

@router.get("/health")
def health_check():
    api_key = os.getenv("OPENROUTER_API_KEY")
    return {
        "status": "ok",
        "api_key_present": bool(api_key),
        "api_key_length": len(api_key) if api_key else 0,
        "api_key_preview": api_key[:20] + "..." if api_key and len(api_key) > 20 else "Not set"
    }
