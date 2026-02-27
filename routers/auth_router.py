from fastapi import APIRouter, HTTPException, status
from models.schemas import TokenRequest, Token
from services.auth_service import authenticate_user, create_access_token
from models import storage

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/token", response_model=Token)
def login(request: TokenRequest):
    """Login with username & password to get JWT token.
    Demo: admin/admin123 or guest/guest123"""
    username = authenticate_user(request.username, request.password)
    if not username:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password.",
        )
    session_id = storage.create_session(username)
    token = create_access_token({"sub": username, "session_id": session_id})
    return Token(access_token=token, token_type="bearer")