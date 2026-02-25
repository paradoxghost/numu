from fastapi import APIRouter

router = APIRouter(prefix="/api", tags=["health"])


@router.get("/health")
def health() -> dict:
    return {"success": True, "data": {"status": "ok", "service": "numu-policy-analytics"}}
