from fastapi import APIRouter
from src.utils.logging import setup_logger

# Set up logger
logger = setup_logger("health_api")

# Create router
router = APIRouter(tags=["health"])


@router.get("/healthz")
async def health_check():
    """Health check endpoint."""
    logger.info("Health check requested")
    return {"status": "healthy"} 