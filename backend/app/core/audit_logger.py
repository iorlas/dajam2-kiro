"""
Comprehensive audit logging system.
"""
import logging
from datetime import datetime
from typing import Optional, Dict, Any
from sqlalchemy.orm import Session
from fastapi import Request

from app.models.auth_event import AuthEvent
from .exceptions import generate_correlation_id


# Configure audit logger
audit_logger = logging.getLogger("audit")
audit_logger.setLevel(logging.INFO)

# Create handler if not exists
if not audit_logger.handlers:
    handler = logging.StreamHandler()
    formatter = logging.Formatter(
        '%(asctime)s - AUDIT - %(levelname)s - %(message)s'
    )
    handler.setFormatter(formatter)
    audit_logger.addHandler(handler)


class AuditLogger:
    """Centralized audit logging for authentication and security events."""
    
    @staticmethod
    def log_auth_event(
        db: Session,
        event_type: str,
        user_id: Optional[int] = None,
        request: Optional[Request] = None,
        additional_data: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Log authentication event to database and audit log.
        
        Args:
            db: Database session
            event_type: Type of authentication event
            user_id: User ID (if available)
            request: FastAPI request object
            additional_data: Additional context data
            
        Returns:
            Correlation ID for the event
        """
        correlation_id = generate_correlation_id()
        
        # Extract request information
        ip_address = None
        user_agent = None
        
        if request:
            ip_address = request.client.host if request.client else None
            user_agent = request.headers.get("user-agent")
        
        # Create database record
        try:
            auth_event = AuthEvent(
                user_id=user_id,
                event_type=event_type,
                ip_address=ip_address,
                user_agent=user_agent
            )
            db.add(auth_event)
            db.commit()
        except Exception as e:
            # Log error but don't fail the main operation
            audit_logger.error(
                f"Failed to log auth event to database [{correlation_id}]: {str(e)}"
            )
            db.rollback()
        
        # Log to audit log
        audit_data = {
            "correlation_id": correlation_id,
            "event_type": event_type,
            "user_id": user_id,
            "ip_address": ip_address,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        if additional_data:
            audit_data.update(additional_data)
        
        audit_logger.info(f"AUTH_EVENT: {audit_data}")
        
        return correlation_id
    
    @staticmethod
    def log_error_event(
        correlation_id: str,
        error_type: str,
        error_message: str,
        user_id: Optional[int] = None,
        request: Optional[Request] = None,
        additional_context: Optional[Dict[str, Any]] = None
    ) -> None:
        """
        Log error event for audit purposes.
        
        Args:
            correlation_id: Correlation ID for tracking
            error_type: Type of error
            error_message: Error message
            user_id: User ID (if available)
            request: FastAPI request object
            additional_context: Additional context data
        """
        # Extract request information
        ip_address = None
        path = None
        method = None
        
        if request:
            ip_address = request.client.host if request.client else None
            path = str(request.url.path)
            method = request.method
        
        # Log to audit log
        audit_data = {
            "correlation_id": correlation_id,
            "event_type": "ERROR",
            "error_type": error_type,
            "error_message": error_message,
            "user_id": user_id,
            "ip_address": ip_address,
            "path": path,
            "method": method,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        if additional_context:
            audit_data.update(additional_context)
        
        audit_logger.error(f"ERROR_EVENT: {audit_data}")
    
    @staticmethod
    def log_security_event(
        db: Session,
        event_type: str,
        severity: str,
        description: str,
        user_id: Optional[int] = None,
        request: Optional[Request] = None,
        additional_data: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Log security-related event.
        
        Args:
            db: Database session
            event_type: Type of security event
            severity: Severity level (LOW, MEDIUM, HIGH, CRITICAL)
            description: Event description
            user_id: User ID (if available)
            request: FastAPI request object
            additional_data: Additional context data
            
        Returns:
            Correlation ID for the event
        """
        correlation_id = generate_correlation_id()
        
        # Extract request information
        ip_address = None
        user_agent = None
        path = None
        method = None
        
        if request:
            ip_address = request.client.host if request.client else None
            user_agent = request.headers.get("user-agent")
            path = str(request.url.path)
            method = request.method
        
        # Log to audit log
        audit_data = {
            "correlation_id": correlation_id,
            "event_type": "SECURITY",
            "security_event_type": event_type,
            "severity": severity,
            "description": description,
            "user_id": user_id,
            "ip_address": ip_address,
            "user_agent": user_agent,
            "path": path,
            "method": method,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        if additional_data:
            audit_data.update(additional_data)
        
        # Use appropriate log level based on severity
        if severity in ["HIGH", "CRITICAL"]:
            audit_logger.critical(f"SECURITY_EVENT: {audit_data}")
        elif severity == "MEDIUM":
            audit_logger.warning(f"SECURITY_EVENT: {audit_data}")
        else:
            audit_logger.info(f"SECURITY_EVENT: {audit_data}")
        
        return correlation_id
    
    @staticmethod
    def log_data_access_event(
        user_id: int,
        resource_type: str,
        resource_id: Optional[str],
        action: str,
        request: Optional[Request] = None,
        additional_data: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Log data access event for compliance.
        
        Args:
            user_id: User ID accessing the data
            resource_type: Type of resource (vehicle, fuel_entry, etc.)
            resource_id: ID of the specific resource
            action: Action performed (CREATE, READ, UPDATE, DELETE)
            request: FastAPI request object
            additional_data: Additional context data
            
        Returns:
            Correlation ID for the event
        """
        correlation_id = generate_correlation_id()
        
        # Extract request information
        ip_address = None
        path = None
        method = None
        
        if request:
            ip_address = request.client.host if request.client else None
            path = str(request.url.path)
            method = request.method
        
        # Log to audit log
        audit_data = {
            "correlation_id": correlation_id,
            "event_type": "DATA_ACCESS",
            "user_id": user_id,
            "resource_type": resource_type,
            "resource_id": resource_id,
            "action": action,
            "ip_address": ip_address,
            "path": path,
            "method": method,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        if additional_data:
            audit_data.update(additional_data)
        
        audit_logger.info(f"DATA_ACCESS_EVENT: {audit_data}")
        
        return correlation_id


# Authentication event types
class AuthEventType:
    SIGNUP = "signup"
    SIGNIN_SUCCESS = "signin_success"
    SIGNIN_FAILED = "signin_failed"
    SIGNOUT = "signout"
    SESSION_EXPIRED = "session_expired"
    PASSWORD_CHANGE = "password_change"
    PROFILE_UPDATE = "profile_update"
    ACCOUNT_DELETION = "account_deletion"


# Security event types
class SecurityEventType:
    MULTIPLE_FAILED_LOGINS = "multiple_failed_logins"
    SUSPICIOUS_ACTIVITY = "suspicious_activity"
    UNAUTHORIZED_ACCESS_ATTEMPT = "unauthorized_access_attempt"
    DATA_EXPORT = "data_export"
    BULK_DATA_ACCESS = "bulk_data_access"


# Data access actions
class DataAccessAction:
    CREATE = "CREATE"
    READ = "READ"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    EXPORT = "EXPORT"


# Severity levels
class SeverityLevel:
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"