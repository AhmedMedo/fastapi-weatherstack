"""Cache module."""

from app.cache.base import CacheInterface
from app.cache.memory import MemoryCache

__all__ = ["CacheInterface", "MemoryCache"]
