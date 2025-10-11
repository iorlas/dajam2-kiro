"""
Tests for authentication API endpoints.
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
# Import all models to ensure they're registered with SQLAlchemy
from app.models import Base, User, AuthEvent, AuthSession, Vehicle, FuelEntry
from app.database.connection import get_db
from app.core.security import hash_password
from main import app


# Test database setup
@pytest.fixture(scope="function")
def test_db():
    """Create a test database with all tables."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False}
    )
    # Create all tables
    Base.metadata.create_all(engine)
    
    # Create session factory
    TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    def override_get_db():
        """Override database dependency for testing."""
        db = TestSessionLocal()
        try:
            yield db
        finally:
            db.close()
    
    # Override the dependency
    app.dependency_overrides[get_db] = override_get_db
    
    # Return session factory for direct use in tests
    yield TestSessionLocal
    
    # Clean up
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def db_session(test_db):
    """Create a test database session."""
    session = test_db()
    yield session
    session.close()


@pytest.fixture(scope="function")
def client(test_db):
    """Create a test client with database dependency override."""
    client = TestClient(app)
    yield client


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


class TestSignup:
    """Test user signup endpoint."""
    
    def test_signup_success(self, client, db_session):
        """Test successful user signup."""
        signup_data = {
            "email": "newuser@example.com",
            "password": "password123",
            "display_name": "New User"
        }
        
        response = client.post("/api/auth/signup", json=signup_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Account created successfully"
        assert data["user"]["email"] == "newuser@example.com"
        assert data["user"]["display_name"] == "New User"
        assert "session_id" in response.cookies
        
        # Verify user was created in database
        user = db_session.query(User).filter(User.email == "newuser@example.com").first()
        assert user is not None
        assert user.display_name == "New User"
        
        # Verify auth event was logged
        event = db_session.query(AuthEvent).filter(AuthEvent.event_type == "signup").first()
        assert event is not None
        assert event.user_id == user.id
    
    def test_signup_duplicate_email(self, client, test_user):
        """Test signup with duplicate email."""
        signup_data = {
            "email": "test@example.com",  # Same as test_user
            "password": "password123"
        }
        
        response = client.post("/api/auth/signup", json=signup_data)
        
        assert response.status_code == 400
        assert "Email already registered" in response.json()["detail"]
    
    def test_signup_invalid_email(self, client):
        """Test signup with invalid email format."""
        signup_data = {
            "email": "invalid-email",
            "password": "password123"
        }
        
        response = client.post("/api/auth/signup", json=signup_data)
        
        assert response.status_code == 422  # Pydantic validation error
    
    def test_signup_weak_password(self, client):
        """Test signup with weak password."""
        test_cases = [
            {"email": "test@example.com", "password": "short"},  # Too short
            {"email": "test@example.com", "password": "12345678"},  # No letters
            {"email": "test@example.com", "password": "password"},  # No numbers
        ]
        
        for signup_data in test_cases:
            response = client.post("/api/auth/signup", json=signup_data)
            assert response.status_code == 400
            assert "Password must" in response.json()["detail"]


class TestSignin:
    """Test user signin endpoint."""
    
    def test_signin_success(self, client, test_user, db_session):
        """Test successful signin."""
        signin_data = {
            "email": "test@example.com",
            "password": "password123"
        }
        
        response = client.post("/api/auth/signin", json=signin_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Signed in successfully"
        assert data["user"]["email"] == "test@example.com"
        assert "session_id" in response.cookies
        
        # Verify auth event was logged
        event = db_session.query(AuthEvent).filter(
            AuthEvent.event_type == "signin_success"
        ).first()
        assert event is not None
        assert event.user_id == test_user.id
    
    def test_signin_invalid_email(self, client, db_session):
        """Test signin with non-existent email."""
        signin_data = {
            "email": "nonexistent@example.com",
            "password": "password123"
        }
        
        response = client.post("/api/auth/signin", json=signin_data)
        
        assert response.status_code == 401
        assert "Invalid email or password" in response.json()["detail"]
        
        # Verify failed signin was logged
        event = db_session.query(AuthEvent).filter(
            AuthEvent.event_type == "signin_failed"
        ).first()
        assert event is not None
        assert event.user_id is None
    
    def test_signin_wrong_password(self, client, test_user, db_session):
        """Test signin with wrong password."""
        signin_data = {
            "email": "test@example.com",
            "password": "wrongpassword"
        }
        
        response = client.post("/api/auth/signin", json=signin_data)
        
        assert response.status_code == 401
        assert "Invalid email or password" in response.json()["detail"]
        
        # Verify failed signin was logged
        event = db_session.query(AuthEvent).filter(
            AuthEvent.event_type == "signin_failed"
        ).first()
        assert event is not None
        assert event.user_id == test_user.id


class TestSignout:
    """Test user signout endpoint."""
    
    def test_signout_success(self, client, test_user, db_session):
        """Test successful signout."""
        # First sign in to get a session
        signin_data = {
            "email": "test@example.com",
            "password": "password123"
        }
        signin_response = client.post("/api/auth/signin", json=signin_data)
        assert signin_response.status_code == 200
        
        # Now sign out
        response = client.post("/api/auth/signout")
        
        assert response.status_code == 200
        assert response.json()["message"] == "Signed out successfully"
        
        # Verify auth event was logged
        event = db_session.query(AuthEvent).filter(
            AuthEvent.event_type == "signout"
        ).first()
        assert event is not None
        assert event.user_id == test_user.id
    
    def test_signout_no_session(self, client):
        """Test signout without active session."""
        response = client.post("/api/auth/signout")
        
        assert response.status_code == 200
        assert response.json()["message"] == "Signed out successfully"


class TestGetCurrentUser:
    """Test get current user profile endpoint."""
    
    def test_get_current_user_success(self, client, test_user):
        """Test getting current user profile when authenticated."""
        # First sign in
        signin_data = {
            "email": "test@example.com",
            "password": "password123"
        }
        signin_response = client.post("/api/auth/signin", json=signin_data)
        assert signin_response.status_code == 200
        
        # Get current user profile
        response = client.get("/api/auth/me")
        
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "test@example.com"
        assert data["display_name"] == "Test User"
        assert data["id"] == test_user.id
    
    def test_get_current_user_not_authenticated(self, client):
        """Test getting current user profile when not authenticated."""
        response = client.get("/api/auth/me")
        
        assert response.status_code == 401
        assert "Not authenticated" in response.json()["detail"]


class TestAuthFlow:
    """Test complete authentication flow."""
    
    def test_complete_auth_flow(self, client, db_session):
        """Test complete signup -> signin -> get profile -> signout flow."""
        # 1. Signup
        signup_data = {
            "email": "flowtest@example.com",
            "password": "password123",
            "display_name": "Flow Test User"
        }
        signup_response = client.post("/api/auth/signup", json=signup_data)
        assert signup_response.status_code == 200
        
        # 2. Get profile (should work immediately after signup)
        profile_response = client.get("/api/auth/me")
        assert profile_response.status_code == 200
        assert profile_response.json()["email"] == "flowtest@example.com"
        
        # 3. Signout
        signout_response = client.post("/api/auth/signout")
        assert signout_response.status_code == 200
        
        # 4. Try to get profile (should fail after signout)
        profile_response2 = client.get("/api/auth/me")
        assert profile_response2.status_code == 401
        
        # 5. Signin again
        signin_data = {
            "email": "flowtest@example.com",
            "password": "password123"
        }
        signin_response = client.post("/api/auth/signin", json=signin_data)
        assert signin_response.status_code == 200
        
        # 6. Get profile again (should work after signin)
        profile_response3 = client.get("/api/auth/me")
        assert profile_response3.status_code == 200
        assert profile_response3.json()["email"] == "flowtest@example.com"