"""
Authentication API endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, Response, Request
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from typing import Optional

from app.database.connection import get_db
from app.models.user import User
from app.models.auth_event import AuthEvent
from app.core.security import (
    hash_password, 
    verify_password, 
    validate_password_strength, 
    validate_email_format
)
from app.core.sessions import SessionManager, get_session_cookie_config

router = APIRouter()


# Request/Response models
class SignupRequest(BaseModel):
    email: EmailStr
    password: str
    display_name: Optional[str] = None


class SigninRequest(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    email: str
    display_name: Optional[str]
    preferred_currency: str
    preferred_distance_unit: str
    preferred_volume_unit: str
    timezone: Optional[str]

    class Config:
        from_attributes = True


class AuthResponse(BaseModel):
    user: UserResponse
    message: str


def log_auth_event(db: Session, user_id: Optional[int], event_type: str, request: Request):
    """Log authentication events for audit purposes."""
    event = AuthEvent(
        user_id=user_id,
        event_type=event_type,
        ip_address=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent")
    )
    db.add(event)
    db.commit()


def get_current_user(request: Request, db: Session = Depends(get_db)) -> Optional[User]:
    """Get current user from session cookie."""
    session_id = request.cookies.get("session_id")
    if not session_id:
        return None
    
    return SessionManager.validate_session(db, session_id)


@router.post("/signup", response_model=AuthResponse)
async def signup(
    signup_data: SignupRequest, 
    request: Request,
    response: Response,
    db: Session = Depends(get_db)
):
    """
    Create a new user account and sign them in automatically.
    
    Requirements: 1.1, 1.2, 1.6
    """
    # Validate email format
    email_valid, email_error = validate_email_format(signup_data.email)
    if not email_valid:
        raise HTTPException(status_code=400, detail=email_error)
    
    # Validate password strength
    password_valid, password_error = validate_password_strength(signup_data.password)
    if not password_valid:
        raise HTTPException(status_code=400, detail=password_error)
    
    # Check if email already exists
    existing_user = db.query(User).filter(User.email == signup_data.email.lower()).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create new user
    hashed_password = hash_password(signup_data.password)
    user = User(
        email=signup_data.email.lower(),
        password_hash=hashed_password,
        display_name=signup_data.display_name
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    # Log signup event
    log_auth_event(db, user.id, "signup", request)
    
    # Create session and set cookie
    session_id = SessionManager.create_session(db, user.id)
    cookie_config = get_session_cookie_config()
    response.set_cookie(**cookie_config, value=session_id)
    
    return AuthResponse(
        user=UserResponse.from_orm(user),
        message="Account created successfully"
    )


@router.post("/signin", response_model=AuthResponse)
async def signin(
    signin_data: SigninRequest,
    request: Request,
    response: Response,
    db: Session = Depends(get_db)
):
    """
    Sign in with email and password.
    
    Requirements: 1.4, 1.5
    """
    # Find user by email
    user = db.query(User).filter(User.email == signin_data.email.lower()).first()
    if not user:
        log_auth_event(db, None, "signin_failed", request)
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # Verify password
    if not verify_password(signin_data.password, user.password_hash):
        log_auth_event(db, user.id, "signin_failed", request)
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # Log successful signin
    log_auth_event(db, user.id, "signin_success", request)
    
    # Create session and set cookie
    session_id = SessionManager.create_session(db, user.id)
    cookie_config = get_session_cookie_config()
    response.set_cookie(**cookie_config, value=session_id)
    
    return AuthResponse(
        user=UserResponse.from_orm(user),
        message="Signed in successfully"
    )


@router.post("/signout")
async def signout(
    request: Request,
    response: Response,
    db: Session = Depends(get_db)
):
    """
    Sign out and invalidate session.
    
    Requirements: 1.5
    """
    session_id = request.cookies.get("session_id")
    
    if session_id:
        # Get user for logging before invalidating session
        user = SessionManager.validate_session(db, session_id)
        
        # Invalidate session
        SessionManager.invalidate_session(db, session_id)
        
        # Log signout event
        if user:
            log_auth_event(db, user.id, "signout", request)
    
    # Clear session cookie
    response.delete_cookie("session_id", path="/")
    
    return {"message": "Signed out successfully"}


@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(
    request: Request,
    db: Session = Depends(get_db)
):
    """
    Get current user profile information.
    
    Requirements: 1.1
    """
    user = get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    return UserResponse.from_orm(user)