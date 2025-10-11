"""
Authentication API endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, Response, Request
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional

from app.database.connection import get_db
from app.models.user import User
from app.core.security import hash_password, verify_password
from app.core.validation import validate_email_format, validate_password_strength
from app.core.exceptions import ValidationError, AuthenticationError
from app.core.audit_logger import AuditLogger, AuthEventType
from app.core.sessions import SessionManager, get_session_cookie_config

router = APIRouter()


# Request/Response models
class SignupRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    
    email: EmailStr
    password: str
    display_name: Optional[str] = Field(None, alias="displayName")


class SigninRequest(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
        populate_by_name=True,
        # This ensures aliases are used in JSON serialization
        ser_json_by_alias=True
    )
    
    id: int
    email: str
    display_name: Optional[str] = Field(None, alias="displayName")
    preferred_currency: str = Field(alias="preferredCurrency")
    preferred_distance_unit: str = Field(alias="preferredDistanceUnit")
    preferred_volume_unit: str = Field(alias="preferredVolumeUnit")
    timezone: Optional[str] = None


class AuthResponse(BaseModel):
    user: UserResponse
    message: str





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
        raise ValidationError(email_error, field="email")
    
    # Validate password strength
    password_valid, password_error = validate_password_strength(signup_data.password)
    if not password_valid:
        raise ValidationError(password_error, field="password")
    
    # Check if email already exists
    existing_user = db.query(User).filter(User.email == signup_data.email.lower()).first()
    if existing_user:
        raise ValidationError("Email already registered", field="email")
    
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
    AuditLogger.log_auth_event(db, AuthEventType.SIGNUP, user.id, request)
    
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
        AuditLogger.log_auth_event(db, AuthEventType.SIGNIN_FAILED, None, request)
        raise AuthenticationError("Invalid email or password")
    
    # Verify password
    if not verify_password(signin_data.password, user.password_hash):
        AuditLogger.log_auth_event(db, AuthEventType.SIGNIN_FAILED, user.id, request)
        raise AuthenticationError("Invalid email or password")
    
    # Log successful signin
    AuditLogger.log_auth_event(db, AuthEventType.SIGNIN_SUCCESS, user.id, request)
    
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
            AuditLogger.log_auth_event(db, AuthEventType.SIGNOUT, user.id, request)
    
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
        raise AuthenticationError("Not authenticated")
    
    return UserResponse.from_orm(user)