"""
Integration tests for authentication functionality.
This file provides a working version of authentication tests.
"""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base, User, AuthEvent, AuthSession
from app.core.security import hash_password, verify_password
from app.core.sessions import SessionManager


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
        password_hash=hash_password("password123"),
        display_name="Test User"
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


class TestAuthenticationIntegration:
    """Integration tests for authentication functionality."""
    
    def test_user_creation_and_password_verification(self, db_session):
        """Test creating a user and verifying password."""
        # Create user
        password = "testpassword123"
        hashed = hash_password(password)
        
        user = User(
            email="integration@example.com",
            password_hash=hashed,
            display_name="Integration Test User"
        )
        db_session.add(user)
        db_session.commit()
        db_session.refresh(user)
        
        # Verify user was created
        assert user.id is not None
        assert user.email == "integration@example.com"
        assert user.display_name == "Integration Test User"
        
        # Verify password
        assert verify_password(password, user.password_hash) is True
        assert verify_password("wrongpassword", user.password_hash) is False
    
    def test_session_management_integration(self, db_session, test_user):
        """Test complete session management flow."""
        # Create session
        session_id = SessionManager.create_session(db_session, test_user.id)
        assert session_id is not None
        assert len(session_id) > 0
        
        # Validate session
        user = SessionManager.validate_session(db_session, session_id)
        assert user is not None
        assert user.id == test_user.id
        assert user.email == test_user.email
        
        # Invalidate session
        result = SessionManager.invalidate_session(db_session, session_id)
        assert result is True
        
        # Verify session is invalid
        user = SessionManager.validate_session(db_session, session_id)
        assert user is None
    
    def test_auth_event_logging(self, db_session, test_user):
        """Test authentication event logging."""
        # Create auth event
        event = AuthEvent(
            user_id=test_user.id,
            event_type="signin_success",
            ip_address="127.0.0.1",
            user_agent="test-agent"
        )
        db_session.add(event)
        db_session.commit()
        db_session.refresh(event)
        
        # Verify event was logged
        assert event.id is not None
        assert event.user_id == test_user.id
        assert event.event_type == "signin_success"
        assert event.ip_address == "127.0.0.1"
        assert event.user_agent == "test-agent"
        assert event.created_at is not None
    
    def test_multiple_sessions_per_user(self, db_session, test_user):
        """Test that a user can have multiple active sessions."""
        # Create multiple sessions
        session_id1 = SessionManager.create_session(db_session, test_user.id)
        session_id2 = SessionManager.create_session(db_session, test_user.id)
        session_id3 = SessionManager.create_session(db_session, test_user.id)
        
        # All should be different
        assert session_id1 != session_id2
        assert session_id2 != session_id3
        assert session_id1 != session_id3
        
        # All should be valid
        user1 = SessionManager.validate_session(db_session, session_id1)
        user2 = SessionManager.validate_session(db_session, session_id2)
        user3 = SessionManager.validate_session(db_session, session_id3)
        
        assert user1.id == test_user.id
        assert user2.id == test_user.id
        assert user3.id == test_user.id
        
        # Invalidate all user sessions
        count = SessionManager.invalidate_user_sessions(db_session, test_user.id)
        assert count == 3
        
        # All should now be invalid
        assert SessionManager.validate_session(db_session, session_id1) is None
        assert SessionManager.validate_session(db_session, session_id2) is None
        assert SessionManager.validate_session(db_session, session_id3) is None
    
    def test_user_data_isolation(self, db_session):
        """Test that users can only access their own data."""
        # Create two users
        user1 = User(
            email="user1@example.com",
            password_hash=hash_password("password123"),
            display_name="User 1"
        )
        user2 = User(
            email="user2@example.com", 
            password_hash=hash_password("password123"),
            display_name="User 2"
        )
        
        db_session.add(user1)
        db_session.add(user2)
        db_session.commit()
        db_session.refresh(user1)
        db_session.refresh(user2)
        
        # Create sessions for both users
        session1 = SessionManager.create_session(db_session, user1.id)
        session2 = SessionManager.create_session(db_session, user2.id)
        
        # Each session should only return its own user
        validated_user1 = SessionManager.validate_session(db_session, session1)
        validated_user2 = SessionManager.validate_session(db_session, session2)
        
        assert validated_user1.id == user1.id
        assert validated_user1.email == "user1@example.com"
        
        assert validated_user2.id == user2.id
        assert validated_user2.email == "user2@example.com"
        
        # Cross-validation should not work
        assert validated_user1.id != user2.id
        assert validated_user2.id != user1.id