"""Weather API router."""

import logging

from fastapi import APIRouter, Depends, HTTPException, Query

from app.exceptions import (
    APIConfigurationError,
    CityNotFoundError,
    ExternalServiceError,
    RateLimitError,
    WeatherAPIError,
)
from app.models import ErrorResponse, WeatherResponse
from app.services.weather import WeatherService, get_weather_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/weather", tags=["Weather"])


@router.get(
    "",
    response_model=WeatherResponse,
    responses={
        200: {"description": "Current weather data for the requested city"},
        400: {"model": ErrorResponse, "description": "Invalid request or city not found"},
        502: {"model": ErrorResponse, "description": "Weather service error"},
        503: {"model": ErrorResponse, "description": "Service temporarily unavailable"},
    },
    summary="Get current weather",
    description="Fetch current weather conditions for a specified city using the Weatherstack API.",
)
async def get_weather(
    city: str = Query(
        ...,
        min_length=1,
        max_length=100,
        description="City name to get weather for (e.g., 'London', 'New York')",
        examples=["London", "Paris", "Tokyo"],
    ),
    service: WeatherService = Depends(get_weather_service),
) -> WeatherResponse:
    """
    Get current weather for a city.

    - **city**: Name of the city (required)

    Returns current weather conditions including temperature, humidity,
    wind speed, and more. Results are cached for 5 minutes.
    """
    try:
        return await service.get_current_weather(city)

    except CityNotFoundError as e:
        logger.warning(f"City not found: {city}")
        raise HTTPException(
            status_code=400,
            detail={"error": {"code": e.code, "message": e.message}},
        )

    except RateLimitError as e:
        logger.error(f"Rate limit exceeded: {e.message}")
        raise HTTPException(
            status_code=503,
            detail={"error": {"code": e.code, "message": "Weather service temporarily unavailable"}},
        )

    except APIConfigurationError as e:
        logger.error(f"API configuration error: {e.message}")
        raise HTTPException(
            status_code=502,
            detail={"error": {"code": "API_ERROR", "message": "Weather service configuration error"}},
        )

    except ExternalServiceError as e:
        logger.error(f"External service error: {e.message}")
        raise HTTPException(
            status_code=502,
            detail={"error": {"code": e.code, "message": e.message}},
        )

    except WeatherAPIError as e:
        logger.error(f"Weather API error: {e.code} - {e.message}")
        raise HTTPException(
            status_code=502,
            detail={"error": {"code": e.code, "message": e.message}},
        )

    except Exception as e:
        logger.exception(f"Unexpected error fetching weather for city '{city}'")
        raise HTTPException(
            status_code=500,
            detail={"error": {"code": "INTERNAL_ERROR", "message": "An unexpected error occurred"}},
        )
