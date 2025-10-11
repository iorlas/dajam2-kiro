"""
Custom exception classes and global error handling.
"""
import uuid
import logging
from typing import Optional, Dict, Any
from fastapi import HTTPException


logger = logging.getLogger(__name__)


class FuelTrackerException(Exception):
    """Base exception for Fuel Tracker application."""
    
    def __init__(
        self, 
        message: str, 
        code: str = "INTERNAL_ERROR",
        details: Optional[Dict[str, Any]] = None,
        correlation_id: Optional[str] = None
    ):
        self.message = message
        self.code = code
        self.details = details or {}
        self.correlation_id = correlation_id or str(uuid.uuid4())
        super().__init__(self.message)


class ValidationError(FuelTrackerException):
    """Raised when input validation fails."""
    
    def __init__(self, message: str, field: Optional[str] = None, **kwargs):
        super().__init__(message, code="VALIDATION_ERROR", **kwargs)
        if field:
            self.details["field"] = field


class AuthenticationError(FuelTrackerException):
    """Raised when authentication fails."""
    
    def __init__(self, message: str = "Authentication required", **kwargs):
        super().__init__(message, code="AUTHENTICATION_ERROR", **kwargs)


class AuthorizationError(FuelTrackerException):
    """Raised when user lacks permission for an action."""
    
    def __init__(self, message: str = "Access denied", **kwargs):
        super().__init__(message, code="AUTHORIZATION_ERROR", **kwargs)


class NotFoundError(FuelTrackerException):
    """Raised when a requested resource is not found."""
    
    def __init__(self, message: str, resource_type: Optional[str] = None, **kwargs):
        super().__init__(message, code="NOT_FOUND", **kwargs)
        if resource_type:
            self.details["resource_type"] = resource_type


class ConflictError(FuelTrackerException):
    """Raised when an operation conflicts with current state."""
    
    def __init__(self, message: str, **kwargs):
        super().__init__(message, code="CONFLICT", **kwargs)


class DatabaseError(FuelTrackerException):
    """Raised when database operations fail."""
    
    def __init__(self, message: str = "Database operation failed", **kwargs):
        super().__init__(message, code="DATABASE_ERROR", **kwargs)


def generate_correlation_id() -> str:
    """Generate a unique correlation ID for request tracking."""
    return str(uuid.uuid4())


def log_error(
    correlation_id: str,
    error: Exception,
    context: Optional[Dict[str, Any]] = None
) -> None:
    """Log error with correlation ID and context."""
    context = context or {}
    
    logger.error(
        f"Error [{correlation_id}]: {str(error)}",
        extra={
            "correlation_id": correlation_id,
            "error_type": type(error).__name__,
            "context": context
        },
        exc_info=True
    )