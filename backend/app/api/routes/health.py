from datetime import datetime, timezone

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check():
    """
    Basic liveness check.

    Returns HTTP 200 with a status flag and a UTC timestamp so it's easy
    to confirm the API process is up and responding.
    """
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }