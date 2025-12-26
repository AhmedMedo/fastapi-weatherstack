"""Custom exceptions for the Weather API."""


class WeatherAPIError(Exception):
    """Base exception for weather API errors."""

    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(message)


class CityNotFoundError(WeatherAPIError):
    """Raised when the requested city cannot be found."""

    def __init__(self, city: str, message: str = "City not found"):
        self.city = city
        super().__init__(code="CITY_NOT_FOUND", message=message)


class RateLimitError(WeatherAPIError):
    """Raised when API rate limit is exceeded."""

    def __init__(self, message: str = "API rate limit exceeded"):
        super().__init__(code="RATE_LIMIT_EXCEEDED", message=message)


class APIConfigurationError(WeatherAPIError):
    """Raised when there's an API configuration issue (e.g., invalid key)."""

    def __init__(self, message: str = "API configuration error"):
        super().__init__(code="API_CONFIGURATION_ERROR", message=message)


class ExternalServiceError(WeatherAPIError):
    """Raised when the external weather service fails."""

    def __init__(self, code: str = "EXTERNAL_SERVICE_ERROR", message: str = "External service error"):
        super().__init__(code=code, message=message)
