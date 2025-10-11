"""
Tests for session management utilities.
"""
import pytest
from datetime import datetime, timedelta
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.base import Base
from app.models.user import User
from app.models.auth_session import AuthSession
from app.core.sessions import SessionManager, get_session_cookie_config


# Test database setup
@pytest.fixture
def db_session():
    """Create a test database session."""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()


@pytest.fixture
def test_user(db_session):
    """Create a test user."""
    user = User(
        email="test@example.com",
        password_hash="hashed_password",
        display_name="Test User"
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


class TestSessionManager:
    """Test session management functionality."""
    
    def test_create_session(self, db_session, test_user):
        """Test creating a new session."""
        session_id = SessionManager.create_session(db_session, test_user.id)
        
        assert session_id is not None
        assert len(session_id) > 0
        
        # Verify session was created in database
        session = db_session.query(AuthSession).filter(AuthSession.id == session_id).first()
        assert session is not None
        assert session.user_id == test_user.id
        assert session.expires_at > datetime.utcnow()
    
    def test_create_multiple_sessions_different_ids(self, db_session, test_user):
        """Test that multiple sessions get different IDs."""
        session_id1 = SessionManager.create_session(db_session, test_user.id)
        session_id2 = SessionManager.create_session(db_session, test_user.id)
        
        assert session_id1 != session_id2
        
        # Both should exist in database
        session1 = db_session.query(AuthSession).filter(AuthSession.id == session_id1).first()
        session2 = db_session.query(AuthSession).filter(AuthSession.id == session_id2).first()
        assert session1 is not None
        assert session2 is not None
    
    def test_validate_session_valid(self, db_session, test_user):
        """Test validating a valid session."""
        session_id = SessionManager.create_session(db_session, test_user.id)
        
        user = SessionManager.validate_session(db_session, session_id)
        
        assert user is not None
        assert user.id == test_user.id
        assert user.email == test_user.email
    
    def test_validate_session_invalid_id(self, db_session):
        """Test validating with invalid session ID."""
        user = SessionManager.validate_session(db_session, "invalid_session_id")
        assert user is None
    
    def test_validate_session_empty_id(self, db_session):
        """Test validating with empty session ID."""
        user = SessionManager.validate_session(db_session, "")
        assert user is None
        
        user = SessionManager.validate_session(db_session, None)
        assert user is None
    
    def test_validate_session_expired(self, db_session, test_user):
        """Test validating an expired session."""
        session_id = SessionManager.create_session(db_session, test_user.id)
        
        # Manually expire the session
        session = db_session.query(AuthSession).filter(AuthSession.id == session_id).first()
        session.expires_at = datetime.utcnow() - timedelta(hours=1)
        db_session.commit()
        
        user = SessionManager.validate_session(db_session, session_id)
        assert user is None
    
    def test_invalidate_session_valid(self, db_session, test_user):
        """Test invalidating a valid session."""
        session_id = SessionManager.create_session(db_session, test_user.id)
        
        result = SessionManager.invalidate_session(db_session, session_id)
        assert result is True
        
        # Session should no longer exist
        session = db_session.query(AuthSession).filter(AuthSession.id == session_id).first()
        assert session is None
    
    def test_invalidate_session_invalid(self, db_session):
        """Test invalidating an invalid session."""
        result = SessionManager.invalidate_session(db_session, "invalid_session_id")
        assert result is False
        
        result = SessionManager.invalidate_session(db_session, "")
        assert result is False
        
        result = SessionManager.invalidate_session(db_session, None)
        assert result is False
    
    def test_invalidate_user_sessions(self, db_session, test_user):
        """Test invalidating all sessions for a user."""
        # Create multiple sessions
        session_id1 = SessionManager.create_session(db_session, test_user.id)
        session_id2 = SessionManager.create_session(db_session, test_user.id)
        session_id3 = SessionManager.create_session(db_session, test_user.id)
        
        count = SessionManager.invalidate_user_sessions(db_session, test_user.id)
        assert count == 3
        
        # All sessions should be gone
        sessions = db_session.query(AuthSession).filter(AuthSession.user_id == test_user.id).all()
        assert len(sessions) == 0
    
    def test_cleanup_expired_sessions(self, db_session, test_user):
        """Test cleaning up expired sessions."""
        # Create some sessions
        session_id1 = SessionManager.create_session(db_session, test_user.id)
        session_id2 = SessionManager.create_session(db_session, test_user.id)
        
        # Manually expire one session
        session1 = db_session.query(AuthSession).filter(AuthSession.id == session_id1).first()
        session1.expires_at = datetime.utcnow() - timedelta(hours=1)
        db_session.commit()
        
        count = SessionManager.cleanup_expired_sessions(db_session)
        assert count == 1
        
        # Only the non-expired session should remain
        remaining_sessions = db_session.query(AuthSession).all()
        assert len(remaining_sessions) == 1
        assert remaining_sessions[0].id == session_id2


class TestSessionCookieConfig:
    """Test session cookie configuration."""
    
    def test_get_session_cookie_config(self):
        """Test getting session cookie configuration."""
        config = get_session_cookie_config()
        
        assert config["key"] == "session_id"
        assert config["httponly"] is True
        assert config["secure"] is False  # Should be True in production
        assert config["samesite"] == "lax"
        assert config["max_age"] > 0
        assert config["path"] == "/"