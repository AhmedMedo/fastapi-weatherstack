"""Weather service - orchestrates weather data fetching with caching."""

import logging
from typing import Any

from app.cache import CacheInterface, MemoryCache
from app.clients import WeatherstackClient
from app.config import get_settings
from app.helpers import normalize_city_name
from app.models import CurrentWeather, LocationInfo, WeatherResponse

logger = logging.getLogger(__name__)


class WeatherService:
    """
    Service for fetching weather data.

    Orchestrates the weather client and cache following SOLID principles:
    - Single Responsibility: Only handles weather data orchestration
    - Dependency Inversion: Depends on abstractions (CacheInterface)
    """

    def __init__(
        self,
        client: WeatherstackClient | None = None,
        cache: CacheInterface[WeatherResponse] | None = None,
    ):
        """
        Initialize the weather service.

        Args:
            client: Weather API client (defaults to WeatherstackClient).
            cache: Cache implementation (defaults to MemoryCache).
        """
        settings = get_settings()

        self._client = client or WeatherstackClient()
        self._cache = cache or MemoryCache[WeatherResponse](
            maxsize=settings.cache_maxsize,
            ttl=settings.cache_ttl,
        )

    async def get_current_weather(self, city: str) -> WeatherResponse:
        """
        Fetch current weather for a city.

        Args:
            city: City name to fetch weather for.

        Returns:
            WeatherResponse with location and current weather data.

        Raises:
            CityNotFoundError: If the city cannot be found.
            ExternalServiceError: If the API request fails.
        """
        cache_key = normalize_city_name(city)

        # Check cache first
        cached_response = self._cache.get(cache_key)
        if cached_response is not None:
            logger.info(f"Cache hit for city: {city}")
            return cached_response.with_cached(True)

        logger.info(f"Cache miss for city: {city}, fetching from API")

        # Fetch from API
        data = await self._client.get_current_weather(city)

        # Parse response into models
        weather_response = self._parse_response(data)

        # Cache the result
        self._cache.set(cache_key, weather_response)
        logger.info(f"Cached weather data for city: {city}")

        return weather_response

    def _parse_response(self, data: dict[str, Any]) -> WeatherResponse:
        """Parse API response into domain models."""
        location = LocationInfo.from_api_response(data["location"])
        current = CurrentWeather.from_api_response(data["current"])
        return WeatherResponse(location=location, current=current, cached=False)

    async def close(self) -> None:
        """Clean up resources."""
        await self._client.close()


# Service instance management
_weather_service: WeatherService | None = None


def get_weather_service() -> WeatherService:
    """Get or create the weather service singleton."""
    global _weather_service
    if _weather_service is None:
        _weather_service = WeatherService()
    return _weather_service


async def shutdown_weather_service() -> None:
    """Shutdown the weather service and release resources."""
    global _weather_service
    if _weather_service is not None:
        await _weather_service.close()
        _weather_service = None
        logger.info("Weather service shutdown complete")
