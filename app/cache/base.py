"""Abstract cache interface."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar("T")


class CacheInterface(ABC, Generic[T]):
    """Abstract base class for cache implementations."""

    @abstractmethod
    def get(self, key: str) -> T | None:
        """
        Retrieve a value from cache.

        Args:
            key: Cache key.

        Returns:
            Cached value or None if not found/expired.
        """
        pass

    @abstractmethod
    def set(self, key: str, value: T) -> None:
        """
        Store a value in cache.

        Args:
            key: Cache key.
            value: Value to cache.
        """
        pass

    @abstractmethod
    def has(self, key: str) -> bool:
        """
        Check if a key exists in cache.

        Args:
            key: Cache key.

        Returns:
            True if key exists and is not expired.
        """
        pass

    @abstractmethod
    def delete(self, key: str) -> bool:
        """
        Remove a key from cache.

        Args:
            key: Cache key.

        Returns:
            True if key was deleted, False if not found.
        """
        pass

    @abstractmethod
    def clear(self) -> None:
        """Clear all cached items."""
        pass
