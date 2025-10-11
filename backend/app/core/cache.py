"""
Simple in-memory caching for statistics endpoints.

This module provides a lightweight caching mechanism for expensive statistics calculations
to improve response times for dashboard and analytics queries.
"""
import time
from typing import Any, Dict, Optional, Tuple
from functools import wraps
import hashlib
import json


class SimpleCache:
    """Simple in-memory cache with TTL support."""
    
    def __init__(self, default_ttl: int = 300):  # 5 minutes default TTL
        self._cache: Dict[str, Tuple[Any, float]] = {}
        self._default_ttl = default_ttl
    
    def get(self, key: str) -> Optional[Any]:
        """Get value from cache if not expired."""
        if key in self._cache:
            value, expires_at = self._cache[key]
            if time.time() < expires_at:
                return value
            else:
                # Remove expired entry
                del self._cache[key]
        return None
    
    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """Set value in cache with TTL."""
        if ttl is None:
            ttl = self._default_ttl
        expires_at = time.time() + ttl
        self._cache[key] = (value, expires_at)
    
    def delete(self, key: str) -> None:
        """Delete key from cache."""
        if key in self._cache:
            del self._cache[key]
    
    def clear(self) -> None:
        """Clear all cache entries."""
        self._cache.clear()
    
    def cleanup_expired(self) -> None:
        """Remove expired entries from cache."""
        current_time = time.time()
        expired_keys = [
            key for key, (_, expires_at) in self._cache.items()
            if current_time >= expires_at
        ]
        for key in expired_keys:
            del self._cache[key]


# Global cache instance
_statistics_cache = SimpleCache(default_ttl=300)  # 5 minutes for statistics


def cache_key_for_statistics(user_id: int, vehicle_id: Optional[int], period_days: int, **kwargs) -> str:
    """Generate cache key for statistics queries."""
    key_data = {
        'user_id': user_id,
        'vehicle_id': vehicle_id,
        'period_days': period_days,
        **kwargs
    }
    # Create deterministic hash of parameters
    key_str = json.dumps(key_data, sort_keys=True)
    return hashlib.md5(key_str.encode()).hexdigest()


def cached_statistics(ttl: int = 300):
    """Decorator for caching statistics API responses."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Extract user_id and other parameters for cache key
            user_id = None
            vehicle_id = kwargs.get('vehicle_id')
            period_days = kwargs.get('period_days', 30)
            
            # Find user from dependencies
            for arg in args:
                if hasattr(arg, 'id') and hasattr(arg, 'email'):  # User object
                    user_id = arg.id
                    break
            
            if user_id is None:
                # If we can't identify user, don't cache
                return func(*args, **kwargs)
            
            # Generate cache key
            cache_key = cache_key_for_statistics(
                user_id=user_id,
                vehicle_id=vehicle_id,
                period_days=period_days,
                func_name=func.__name__
            )
            
            # Try to get from cache
            cached_result = _statistics_cache.get(cache_key)
            if cached_result is not None:
                return cached_result
            
            # Execute function and cache result
            result = func(*args, **kwargs)
            _statistics_cache.set(cache_key, result, ttl)
            
            return result
        return wrapper
    return decorator


def invalidate_user_statistics_cache(user_id: int) -> None:
    """Invalidate all statistics cache entries for a user."""
    # Since we use hashed keys, we need to clear all cache
    # In a production system, you might want a more sophisticated approach
    _statistics_cache.clear()


def get_cache_stats() -> Dict[str, Any]:
    """Get cache statistics for monitoring."""
    _statistics_cache.cleanup_expired()
    return {
        'entries': len(_statistics_cache._cache),
        'default_ttl': _statistics_cache._default_ttl
    }