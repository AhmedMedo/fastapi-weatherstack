"""
FastAPI Weather Service

A production-ready HTTP API for fetching current weather data using the Weatherstack API.

Features:
- Current weather lookup by city name
- TTL-based caching (5 minutes by default)
- Structured error responses
- OpenAPI documentation at /docs
- SOLID architecture with dependency injection
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.routers import weather
from app.services.weather import shutdown_weather_service

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for startup/shutdown events."""
    # Startup
    logger.info("Weather API starting up...")
    yield
    # Shutdown
    logger.info("Weather API shutting down...")
    await shutdown_weather_service()


app = FastAPI(
    title="Weather API",
    description="A simple API for fetching current weather data from Weatherstack",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# Include routers
app.include_router(weather.router)


@app.get(
    "/health",
    tags=["Health"],
    summary="Health check",
    description="Check if the service is running",
)
async def health_check() -> dict[str, str]:
    """Return health status of the service."""
    return {"status": "healthy"}


@app.get(
    "/",
    tags=["Root"],
    summary="API information",
    include_in_schema=False,
)
async def root() -> dict[str, str]:
    """Return basic API information."""
    return {
        "service": "Weather API",
        "version": "1.0.0",
        "docs": "/docs",
    }
