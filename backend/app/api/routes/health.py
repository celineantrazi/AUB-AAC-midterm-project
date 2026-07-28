from datetime import datetime, timezone

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check():
    """Report whether the API process is responding.

    Args:
        None.

    Returns:
        dict[str, str]: JSON object with a ``status`` value of ``"ok"`` and
        a ``timestamp`` containing the current timezone-aware UTC time in
        ISO 8601 format.

    Raises:
        None.

    Example:
        ``GET /health`` returns
        ``{"status": "ok", "timestamp": "2026-07-26T10:30:00+00:00"}``.
    """
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
