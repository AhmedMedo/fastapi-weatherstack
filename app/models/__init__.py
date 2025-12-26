"""Data models module."""

from app.models.weather import CurrentWeather, LocationInfo
from app.models.responses import ErrorDetail, ErrorResponse, WeatherResponse

__all__ = [
    "CurrentWeather",
    "LocationInfo",
    "WeatherResponse",
    "ErrorDetail",
    "ErrorResponse",
]
