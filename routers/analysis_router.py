import logging
from datetime import datetime
from fastapi import APIRouter, HTTPException, Depends, Request
from fastapi.responses import PlainTextResponse
from slowapi import Limiter
from slowapi.util import get_remote_address
from config import VALID_SECTORS, RATE_LIMIT
from models.schemas import SessionInfo
from models import storage
from services.auth_service import get_current_user
from services.search_service import fetch_market_data
from services.analysis_service import analyze_with_gemini

logger = logging.getLogger(__name__)
limiter = Limiter(key_func=get_remote_address)
router = APIRouter(tags=["Trade Analysis"])


@router.get(
    "/analyze/{sector}",
    response_class=PlainTextResponse,
    responses={
        200: {
            "content": {"text/markdown": {}},
            "description": "Markdown trade analysis report. Can be saved as a .md file.",
        }
    },
    summary="Get trade opportunities report for a sector",
    description="Returns a structured markdown report with trade opportunities for the given Indian market sector.",
)
@limiter.limit(RATE_LIMIT)
async def analyze_sector(
    request: Request,
    sector: str,
    current_user: dict = Depends(get_current_user),
):
    sector = sector.lower().strip()

    if sector not in VALID_SECTORS:
        raise HTTPException(
            status_code=422,
            detail=f"Invalid sector. Choose from: {', '.join(VALID_SECTORS)}"
        )

    session_id = current_user["session_id"]

    cached = storage.get_cached_report(sector)
    if cached:
        storage.increment_session_requests(session_id)
        logger.info(f"Cache hit for sector: {sector}")
        return PlainTextResponse(
    content=cached,
    media_type="text/markdown",
    headers={"Content-Disposition": f"attachment; filename={sector}_report.md"}
)

    try:
        market_data = fetch_market_data(sector)
        logger.info(f"Fetched market data for sector: {sector}")
    except Exception as e:
        logger.warning(f"Market data fetch failed: {e}")
        market_data = f"Could not fetch live data. Using general knowledge for {sector}."

    try:
        report = analyze_with_gemini(sector, market_data)
        logger.info(f"Report generated for sector: {sector}")
    except RuntimeError as e:
        raise HTTPException(status_code=502, detail=str(e))

    storage.cache_report(sector, report)
    storage.increment_session_requests(session_id)

    return PlainTextResponse(
    content=report,
    media_type="text/markdown",
    headers={"Content-Disposition": f"attachment; filename={sector}_report.md"}
)


@router.get("/session/info", response_model=SessionInfo)
async def session_info(current_user: dict = Depends(get_current_user)):
    """Get current session usage info."""
    session = storage.get_session(current_user["session_id"])
    return SessionInfo(
        session_id=current_user["session_id"],
        username=current_user["username"],
        requests_made=session["requests_made"],
        created_at=session["created_at"],
    )