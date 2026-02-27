from pydantic import BaseModel

class TokenRequest(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class AnalysisResponse(BaseModel):
    sector: str
    generated_at: str
    report: str
    session_id: str

class SessionInfo(BaseModel):
    session_id: str
    username: str
    requests_made: int
    created_at: str