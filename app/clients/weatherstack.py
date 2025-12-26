"""Weatherstack API client implementation."""

import logging
from typing import Any

import httpx

from app.clients.base import HttpClientInterface
from app.config import get_settings
from app.exceptions import (
    APIConfigurationError,
    CityNotFoundError,
    ExternalServiceError,
    RateLimitError,
)

logger = logging.getLogger(__name__)


class WeatherstackClient(HttpClientInterface):
    """HTTP client for the Weatherstack weather API."""

    # Error code mappings for Weatherstack API
    ERROR_CITY_NOT_FOUND = {"601", "615"}
    ERROR_INVALID_API_KEY = {"101", "102"}
    ERROR_RATE_LIMIT = {"104"}

    def __init__(self, api_key: str | None = None, base_url: str | None = None):
        """
        Initialize the Weatherstack client.

        Args:
            api_key: Weatherstack API key (defaults to config).
            base_url: Base URL for API (defaults to config).
        """
        settings = get_settings()
        self._api_key = api_key or settings.weatherstack_api_key
        self._base_url = base_url or settings.weatherstack_base_url
        self._client: httpx.AsyncClient | None = None

    async def _get_client(self) -> httpx.AsyncClient:
        """Get or create the async HTTP client."""
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(base_url=self._base_url)
        return self._client

    async def get(
        self,
        endpoint: str,
        params: dict[str, Any] | None = None,
        timeout: float = 10.0,
    ) -> dict[str, Any]:
        """Make a GET request to Weatherstack API."""
        client = await self._get_client()

        # Add API key to params
        request_params = {"access_key": self._api_key}
        if params:
            request_params.update(params)

        try:
            response = await client.get(
                endpoint,
                params=request_params,
                timeout=timeout,
            )
            response.raise_for_status()
            data = response.json()

            # Check for API-level errors (Weatherstack returns 200 with error object)
            if "error" in data:
                self._handle_api_error(data["error"], params)

            return data

        except httpx.TimeoutException as e:
            logger.error(f"Request timeout for endpoint {endpoint}: {e}")
            raise ExternalServiceError(message="Weather service request timed out")
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error for endpoint {endpoint}: {e}")
            raise ExternalServiceError(message=f"Weather service returned status {e.response.status_code}")
        except httpx.RequestError as e:
            logger.error(f"Request error for endpoint {endpoint}: {e}")
            raise ExternalServiceError(message="Failed to connect to weather service")

    def _handle_api_error(self, error_info: dict[str, Any], params: dict[str, Any] | None) -> None:
        """Handle Weatherstack API error responses."""
        error_code = str(error_info.get("code", "UNKNOWN"))
        error_message = error_info.get("info", "Unknown error occurred")

        logger.error(f"Weatherstack API error: {error_code} - {error_message}")

        city = params.get("query", "unknown") if params else "unknown"

        if error_code in self.ERROR_CITY_NOT_FOUND:
            raise CityNotFoundError(city=city, message=error_message)
        elif error_code in self.ERROR_INVALID_API_KEY:
            raise APIConfigurationError(message="Invalid API key configuration")
        elif error_code in self.ERROR_RATE_LIMIT:
            raise RateLimitError(message=error_message)
        else:
            raise ExternalServiceError(code=error_code, message=error_message)

    async def get_current_weather(self, city: str, units: str = "m") -> dict[str, Any]:
        """
        Fetch current weather for a city.

        Args:
            city: City name to fetch weather for.
            units: Temperature units - 'm' (metric), 's' (scientific), 'f' (fahrenheit).

        Returns:
            Raw API response with location and current weather data.
        """
        return await self.get(
            "/current",
            params={"query": city, "units": units},
        )

    async def close(self) -> None:
        """Close the HTTP client."""
        if self._client and not self._client.is_closed:
            await self._client.aclose()
            logger.debug("Weatherstack client closed")
