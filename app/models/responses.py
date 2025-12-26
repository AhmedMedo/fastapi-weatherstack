"""API response models."""

from pydantic import BaseModel, Field

from app.models.weather import CurrentWeather, LocationInfo


class WeatherResponse(BaseModel):
    """Complete weather response combining location and current conditions."""

    location: LocationInfo
    current: CurrentWeather
    cached: bool = Field(False, description="Whether this response was served from cache")

    model_config = {
        "json_schema_extra": {
            "example": {
                "location": {
                    "name": "London",
                    "country": "United Kingdom",
                    "region": "City of London, Greater London",
                    "lat": "51.517",
                    "lon": "-0.106",
                    "timezone_id": "Europe/London",
                    "localtime": "2024-01-15 14:30",
                },
                "current": {
                    "observation_time": "02:30 PM",
                    "temperature": 12,
                    "weather_descriptions": ["Partly cloudy"],
                    "weather_icons": ["https://assets.weatherstack.com/..."],
                    "wind_speed": 15,
                    "wind_degree": 230,
                    "wind_dir": "SW",
                    "pressure": 1012,
                    "precip": 0.1,
                    "humidity": 76,
                    "cloudcover": 50,
                    "feelslike": 10,
                    "uv_index": 2,
                    "visibility": 10,
                },
                "cached": False,
            }
        }
    }

    def with_cached(self, cached: bool = True) -> "WeatherResponse":
        """Return a copy with cached flag set."""
        return WeatherResponse(
            location=self.location,
            current=self.current,
            cached=cached,
        )


class ErrorDetail(BaseModel):
    """Error detail model for structured error responses."""

    code: str = Field(..., description="Error code")
    message: str = Field(..., description="Human-readable error message")


class ErrorResponse(BaseModel):
    """Standardized error response."""

    error: ErrorDetail

    model_config = {
        "json_schema_extra": {
            "example": {
                "error": {
                    "code": "CITY_NOT_FOUND",
                    "message": "Could not find weather data for the specified city",
                }
            }
        }
    }
