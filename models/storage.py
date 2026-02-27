from datetime import datetime
from typing import Dict, Any
import uuid

# In-memory storage
sessions: Dict[str, Dict[str, Any]] = {}
report_cache: Dict[str, tuple] = {}
CACHE_TTL_SECONDS = 3600


def create_session(username: str) -> str:
    session_id = str(uuid.uuid4())
    sessions[session_id] = {
        "username": username,
        "requests_made": 0,
        "created_at": datetime.utcnow().isoformat(),
    }
    return session_id


def get_session(session_id: str):
    return sessions.get(session_id)


def increment_session_requests(session_id: str):
    if session_id in sessions:
        sessions[session_id]["requests_made"] += 1


def get_cached_report(sector: str):
    if sector in report_cache:
        report, ts = report_cache[sector]
        age = (datetime.utcnow() - ts).total_seconds()
        if age < CACHE_TTL_SECONDS:
            return report
        del report_cache[sector]
    return None


def cache_report(sector: str, report: str):
    report_cache[sector] = (report, datetime.utcnow())