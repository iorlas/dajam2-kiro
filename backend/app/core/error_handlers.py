"""
Global error handlers for FastAPI application.
"""
import logging
from typing import Dict, Any
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from pydantic import ValidationError as PydanticValidationError

from .exceptions import (
    FuelTrackerException,
    ValidationError,
    AuthenticationError,
    AuthorizationError,
    NotFoundError,
    ConflictError,
    DatabaseError,
    generate_correlation_id,
    log_error
)
from .audit_logger import AuditLogger


logger = logging.getLogger(__name__)


def create_error_response(
    status_code: int,
    code: str,
    message: str,
    correlation_id: str,
    details: Dict[str, Any] = None
) -> JSONResponse:
    """Create standardized error response."""
    return JSONResponse(
        status_code=status_code,
        content={
            "error": {
                "code": code,
                "message": message,
                "details": details or {},
                "correlationId": correlation_id
            }
        }
    )


async def fuel_tracker_exception_handler(
    request: Request, 
    exc: FuelTrackerException
) -> JSONResponse:
    """Handle custom FuelTracker exceptions."""
    
    # Map exception types to HTTP status codes
    status_map = {
        ValidationError: 400,
        AuthenticationError: 401,
        AuthorizationError: 403,
        NotFoundError: 404,
        ConflictError: 409,
        DatabaseError: 500,
        FuelTrackerException: 500  # Default for base exception
    }
    
    status_code = status_map.get(type(exc), 500)
    
    # Log error for server errors (5xx)
    if status_code >= 500:
        log_error(
            exc.correlation_id,
            exc,
            context={
                "path": request.url.path,
                "method": request.method,
                "user_agent": request.headers.get("user-agent"),
                "ip": request.client.host if request.client else None
            }
        )
        
        # Also log to audit system
        AuditLogger.log_error_event(
            correlation_id=exc.correlation_id,
            error_type=exc.code,
            error_message=exc.message,
            request=request
        )
    
    return create_error_response(
        status_code=status_code,
        code=exc.code,
        message=exc.message,
        correlation_id=exc.correlation_id,
        details=exc.details
    )


async def http_exception_handler(
    request: Request, 
    exc: HTTPException
) -> JSONResponse:
    """Handle FastAPI HTTP exceptions."""
    correlation_id = generate_correlation_id()
    
    # Log server errors
    if exc.status_code >= 500:
        log_error(
            correlation_id,
            exc,
            context={
                "path": request.url.path,
                "method": request.method,
                "status_code": exc.status_code
            }
        )
        
        # Also log to audit system
        AuditLogger.log_error_event(
            correlation_id=correlation_id,
            error_type="HTTP_ERROR",
            error_message=exc.detail,
            request=request
        )
    
    return create_error_response(
        status_code=exc.status_code,
        code="HTTP_ERROR",
        message=exc.detail,
        correlation_id=correlation_id
    )


async def validation_exception_handler(
    request: Request, 
    exc: RequestValidationError
) -> JSONResponse:
    """Handle Pydantic validation errors."""
    correlation_id = generate_correlation_id()
    
    # Extract validation error details
    errors = []
    for error in exc.errors():
        field_path = " -> ".join(str(loc) for loc in error["loc"])
        errors.append({
            "field": field_path,
            "message": error["msg"],
            "type": error["type"]
        })
    
    return create_error_response(
        status_code=400,
        code="VALIDATION_ERROR",
        message="Input validation failed",
        correlation_id=correlation_id,
        details={"errors": errors}
    )


async def sqlalchemy_exception_handler(
    request: Request, 
    exc: SQLAlchemyError
) -> JSONResponse:
    """Handle SQLAlchemy database errors."""
    correlation_id = generate_correlation_id()
    
    # Log database errors
    log_error(
        correlation_id,
        exc,
        context={
            "path": request.url.path,
            "method": request.method,
            "error_type": type(exc).__name__
        }
    )
    
    # Also log to audit system
    AuditLogger.log_error_event(
        correlation_id=correlation_id,
        error_type="DATABASE_ERROR",
        error_message=str(exc),
        request=request
    )
    
    # Handle specific database errors
    if isinstance(exc, IntegrityError):
        # Check for common constraint violations
        error_msg = str(exc.orig) if hasattr(exc, 'orig') else str(exc)
        
        if "UNIQUE constraint failed" in error_msg:
            if "email" in error_msg:
                message = "Email address is already registered"
            else:
                message = "A record with this information already exists"
            
            return create_error_response(
                status_code=409,
                code="CONFLICT",
                message=message,
                correlation_id=correlation_id
            )
        
        elif "FOREIGN KEY constraint failed" in error_msg:
            return create_error_response(
                status_code=400,
                code="VALIDATION_ERROR",
                message="Referenced record does not exist",
                correlation_id=correlation_id
            )
    
    # Generic database error
    return create_error_response(
        status_code=500,
        code="DATABASE_ERROR",
        message="Database operation failed",
        correlation_id=correlation_id
    )


async def generic_exception_handler(
    request: Request, 
    exc: Exception
) -> JSONResponse:
    """Handle unexpected exceptions."""
    correlation_id = generate_correlation_id()
    
    # Log unexpected errors
    log_error(
        correlation_id,
        exc,
        context={
            "path": request.url.path,
            "method": request.method,
            "error_type": type(exc).__name__
        }
    )
    
    # Also log to audit system
    AuditLogger.log_error_event(
        correlation_id=correlation_id,
        error_type="UNEXPECTED_ERROR",
        error_message=str(exc),
        request=request
    )
    
    return create_error_response(
        status_code=500,
        code="INTERNAL_ERROR",
        message="An unexpected error occurred",
        correlation_id=correlation_id
    )