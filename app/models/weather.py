"""Weather-related data models."""

from pydantic import BaseModel, Field


class LocationInfo(BaseModel):
    """Location information from weather API."""

    name: str = Field(..., description="City name")
    country: str = Field(..., description="Country name")
    region: str = Field(..., description="Region/state name")
    lat: str = Field(..., description="Latitude")
    lon: str = Field(..., description="Longitude")
    timezone_id: str = Field(..., description="Timezone identifier")
    localtime: str = Field(..., description="Local time at the location")

    @classmethod
    def from_api_response(cls, data: dict) -> "LocationInfo":
        """Create LocationInfo from API response data."""
        return cls(
            name=data["name"],
            country=data["country"],
            region=data["region"],
            lat=data["lat"],
            lon=data["lon"],
            timezone_id=data["timezone_id"],
            localtime=data["localtime"],
        )


class CurrentWeather(BaseModel):
    """Current weather conditions."""

    observation_time: str = Field(..., description="Time of observation (UTC)")
    temperature: int = Field(..., description="Temperature in Celsius")
    weather_descriptions: list[str] = Field(..., description="Weather condition descriptions")
    weather_icons: list[str] = Field(..., description="Weather icon URLs")
    wind_speed: int = Field(..., description="Wind speed in km/h")
    wind_degree: int = Field(..., description="Wind direction in degrees")
    wind_dir: str = Field(..., description="Wind direction compass")
    pressure: int = Field(..., description="Atmospheric pressure in mb")
    precip: float = Field(..., description="Precipitation in mm")
    humidity: int = Field(..., description="Humidity percentage")
    cloudcover: int = Field(..., description="Cloud cover percentage")
    feelslike: int = Field(..., description="Feels like temperature in Celsius")
    uv_index: int = Field(..., description="UV index")
    visibility: int = Field(..., description="Visibility in km")

    @classmethod
    def from_api_response(cls, data: dict) -> "CurrentWeather":
        """Create CurrentWeather from API response data."""
        return cls(
            observation_time=data["observation_time"],
            temperature=data["temperature"],
            weather_descriptions=data["weather_descriptions"],
            weather_icons=data["weather_icons"],
            wind_speed=data["wind_speed"],
            wind_degree=data["wind_degree"],
            wind_dir=data["wind_dir"],
            pressure=data["pressure"],
            precip=data["precip"],
            humidity=data["humidity"],
            cloudcover=data["cloudcover"],
            feelslike=data["feelslike"],
            uv_index=data["uv_index"],
            visibility=data["visibility"],
        )
