"""
Tests for security utilities.
"""
import pytest
from app.core.security import (
    hash_password,
    verify_password,
    validate_password_strength,
    validate_email_format
)


class TestPasswordHashing:
    """Test password hashing and verification."""
    
    def test_hash_password_returns_different_hash_each_time(self):
        """Test that hashing the same password returns different hashes."""
        password = "testpassword123"
        hash1 = hash_password(password)
        hash2 = hash_password(password)
        
        assert hash1 != hash2
        assert len(hash1) > 0
        assert len(hash2) > 0
    
    def test_verify_password_with_correct_password(self):
        """Test password verification with correct password."""
        password = "testpassword123"
        hashed = hash_password(password)
        
        assert verify_password(password, hashed) is True
    
    def test_verify_password_with_incorrect_password(self):
        """Test password verification with incorrect password."""
        password = "testpassword123"
        wrong_password = "wrongpassword456"
        hashed = hash_password(password)
        
        assert verify_password(wrong_password, hashed) is False
    
    def test_verify_password_with_empty_password(self):
        """Test password verification with empty password."""
        password = "testpassword123"
        hashed = hash_password(password)
        
        assert verify_password("", hashed) is False


class TestPasswordValidation:
    """Test password strength validation."""
    
    def test_valid_password(self):
        """Test validation of valid password."""
        valid_passwords = [
            "password123",
            "MyPass12",  # Fixed: now 8 characters
            "test1234",
            "A1bcdefgh",
            "longpassword1"
        ]
        
        for password in valid_passwords:
            is_valid, error = validate_password_strength(password)
            assert is_valid is True, f"Password '{password}' failed validation: {error}"
            assert error is None
    
    def test_password_too_short(self):
        """Test validation of password that's too short."""
        short_passwords = [
            "pass1",
            "a1",
            "1234567",  # 7 chars
            ""
        ]
        
        for password in short_passwords:
            is_valid, error = validate_password_strength(password)
            assert is_valid is False
            assert "at least 8 characters" in error
    
    def test_password_no_letter(self):
        """Test validation of password without letters."""
        no_letter_passwords = [
            "12345678",
            "!@#$%^&*1",
            "987654321"
        ]
        
        for password in no_letter_passwords:
            is_valid, error = validate_password_strength(password)
            assert is_valid is False
            assert "at least one letter" in error
    
    def test_password_no_number(self):
        """Test validation of password without numbers."""
        no_number_passwords = [
            "password",
            "abcdefgh",
            "MyPassword"
        ]
        
        for password in no_number_passwords:
            is_valid, error = validate_password_strength(password)
            assert is_valid is False
            assert "at least one number" in error


class TestEmailValidation:
    """Test email format validation."""
    
    def test_valid_emails(self):
        """Test validation of valid email addresses."""
        valid_emails = [
            "test@example.com",
            "user.name@domain.co.uk",
            "user+tag@example.org",
            "firstname.lastname@company.com",
            "user123@test-domain.com"
        ]
        
        for email in valid_emails:
            is_valid, error = validate_email_format(email)
            assert is_valid is True
            assert error is None
    
    def test_invalid_emails(self):
        """Test validation of invalid email addresses."""
        invalid_emails = [
            "invalid-email",
            "@example.com",
            "user@",
            "user@domain",
            "user.domain.com",
            "user@domain.",
            "user name@domain.com",
            ""
        ]
        
        for email in invalid_emails:
            is_valid, error = validate_email_format(email)
            assert is_valid is False
            assert error is not None
    
    def test_empty_email(self):
        """Test validation of empty email."""
        is_valid, error = validate_email_format("")
        assert is_valid is False
        assert "Email is required" in error
    
    def test_whitespace_email(self):
        """Test validation of whitespace-only email."""
        is_valid, error = validate_email_format("   ")
        assert is_valid is False
        assert "Email is required" in error