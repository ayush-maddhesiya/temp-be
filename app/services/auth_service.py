import hashlib
import secrets
from typing import Optional
from fastapi import HTTPException, Header

# FIXED IMPORT: pointing to the new location in services
from app.services.db_service import get_user, create_user

# Simple token storage (in-memory for single user)
_active_token: Optional[str] = None
_token_user_id: Optional[int] = None

def hash_password(password: str) -> str:
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash"""
    return hash_password(plain_password) == hashed_password

def create_token() -> str:
    """Generate a random token"""
    return secrets.token_hex(32)

def authenticate_user(username: str, password: str) -> Optional[dict]:
    """Authenticate user with username and password"""
    user = get_user(username)
    if user and verify_password(password, user["password"]):
        return user
    return None

def register_user(username: str, password: str) -> bool:
    """Register a new user"""
    hashed_pw = hash_password(password)
    return create_user(username, hashed_pw)

def set_active_token(token: str, user_id: int):
    """Set the active token for the session"""
    global _active_token, _token_user_id
    _active_token = token
    _token_user_id = user_id

def verify_token(authorization: str = Header(None)) -> int:
    """Verify the token and return user_id"""
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing authorization header")
    
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header format")
    
    token = authorization.replace("Bearer ", "")
    
    if token != _active_token:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    
    return _token_user_id