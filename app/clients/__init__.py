"""HTTP clients module."""

from app.clients.base import HttpClientInterface
from app.clients.weatherstack import WeatherstackClient

__all__ = ["HttpClientInterface", "WeatherstackClient"]
