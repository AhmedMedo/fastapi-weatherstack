"""In-memory TTL cache implementation."""

import logging
from typing import TypeVar

from cachetools import TTLCache

from app.cache.base import CacheInterface

logger = logging.getLogger(__name__)

T = TypeVar("T")


class MemoryCache(CacheInterface[T]):
    """In-memory cache with TTL (Time To Live) expiration."""

    def __init__(self, maxsize: int = 100, ttl: int = 300):
        """
        Initialize memory cache.

        Args:
            maxsize: Maximum number of items to cache.
            ttl: Time to live in seconds (default: 5 minutes).
        """
        self._cache: TTLCache[str, T] = TTLCache(maxsize=maxsize, ttl=ttl)
        self._ttl = ttl
        self._maxsize = maxsize
        logger.info(f"Initialized memory cache: maxsize={maxsize}, ttl={ttl}s")

    def get(self, key: str) -> T | None:
        """Retrieve a value from cache."""
        value = self._cache.get(key)
        if value is not None:
            logger.debug(f"Cache hit: {key}")
        else:
            logger.debug(f"Cache miss: {key}")
        return value

    def set(self, key: str, value: T) -> None:
        """Store a value in cache."""
        self._cache[key] = value
        logger.debug(f"Cached: {key}")

    def has(self, key: str) -> bool:
        """Check if a key exists in cache."""
        return key in self._cache

    def delete(self, key: str) -> bool:
        """Remove a key from cache."""
        try:
            del self._cache[key]
            logger.debug(f"Deleted from cache: {key}")
            return True
        except KeyError:
            return False

    def clear(self) -> None:
        """Clear all cached items."""
        self._cache.clear()
        logger.info("Cache cleared")

    @property
    def size(self) -> int:
        """Get current number of cached items."""
        return len(self._cache)
