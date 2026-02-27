import os

SECRET_KEY = os.getenv("SECRET_KEY", "your-super-secret-key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

RATE_LIMIT = "5/minute"

VALID_SECTORS = [
    "pharmaceuticals", "technology", "agriculture", "automobile",
    "textiles", "chemicals", "steel", "energy", "finance",
    "infrastructure", "fmcg", "it", "banking", "real estate"
]