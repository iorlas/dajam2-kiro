"""
Session management utilities for authentication.
"""
import secrets
from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy.orm import Session
from app.models.auth_session import AuthSession
from app.models.user import User


class SessionManager:
    """Manages user authentication sessions."""
    
    # Session configuration
    SESSION_DURATION_HOURS = 24 * 7  # 7 days
    SESSION_ID_LENGTH = 32
    
    @classmethod
    def create_session(cls, db: Session, user_id: int) -> str:
        """
        Create a new session for a user.
        
        Args:
            db: Database session
            user_id: ID of the user to create session for
            
        Returns:
            Session ID string
        """
        # Generate secure random session ID
        session_id = secrets.token_urlsafe(cls.SESSION_ID_LENGTH)
        
        # Calculate expiration time
        expires_at = datetime.utcnow() + timedelta(hours=cls.SESSION_DURATION_HOURS)
        
        # Create session record
        session = AuthSession(
            id=session_id,
            user_id=user_id,
            expires_at=expires_at
        )
        
        db.add(session)
        db.commit()
        
        return session_id
    
    @classmethod
    def validate_session(cls, db: Session, session_id: str) -> Optional[User]:
        """
        Validate a session and return the associated user if valid.
        
        Args:
            db: Database session
            session_id: Session ID to validate
            
        Returns:
            User object if session is valid, None otherwise
        """
        if not session_id:
            return None
        
        # Query session with user
        session = db.query(AuthSession).filter(
            AuthSession.id == session_id,
            AuthSession.expires_at > datetime.utcnow()
        ).first()
        
        if not session:
            return None
        
        # Get the user
        user = db.query(User).filter(User.id == session.user_id).first()
        return user
    
    @classmethod
    def invalidate_session(cls, db: Session, session_id: str) -> bool:
        """
        Invalidate a specific session.
        
        Args:
            db: Database session
            session_id: Session ID to invalidate
            
        Returns:
            True if session was found and deleted, False otherwise
        """
        if not session_id:
            return False
        
        session = db.query(AuthSession).filter(AuthSession.id == session_id).first()
        if session:
            db.delete(session)
            db.commit()
            return True
        
        return False
    
    @classmethod
    def invalidate_user_sessions(cls, db: Session, user_id: int) -> int:
        """
        Invalidate all sessions for a specific user.
        
        Args:
            db: Database session
            user_id: User ID whose sessions to invalidate
            
        Returns:
            Number of sessions invalidated
        """
        count = db.query(AuthSession).filter(AuthSession.user_id == user_id).count()
        db.query(AuthSession).filter(AuthSession.user_id == user_id).delete()
        db.commit()
        return count
    
    @classmethod
    def cleanup_expired_sessions(cls, db: Session) -> int:
        """
        Clean up expired sessions from the database.
        
        Args:
            db: Database session
            
        Returns:
            Number of expired sessions cleaned up
        """
        count = db.query(AuthSession).filter(
            AuthSession.expires_at <= datetime.utcnow()
        ).count()
        
        db.query(AuthSession).filter(
            AuthSession.expires_at <= datetime.utcnow()
        ).delete()
        
        db.commit()
        return count


def get_session_cookie_config() -> dict:
    """
    Get configuration for session cookies with security flags.
    
    Returns:
        Dictionary with cookie configuration
    """
    return {
        "key": "session_id",
        "httponly": True,
        "secure": False,  # Set to True in production with HTTPS
        "samesite": "lax",
        "max_age": SessionManager.SESSION_DURATION_HOURS * 3600,  # Convert to seconds
        "path": "/"
    }