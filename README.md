# Weather API

A production-ready FastAPI service that fetches current weather data using the [Weatherstack API](https://weatherstack.com).

## Features

- 🌤️ **Current weather lookup** by city name
- ⚡ **TTL-based caching** (5 minutes default) to reduce API calls
- 📚 **OpenAPI documentation** at `/docs`
- 🐳 **Docker support** for containerized deployment
- 🏗️ **SOLID architecture** with dependency injection
- 🔒 **Production-ready** with proper error handling and logging

## Quick Start

### 1. Get a Weatherstack API Key

Sign up for a free API key at [weatherstack.com/signup/free](https://weatherstack.com/signup/free)

### 2. Run Locally

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set your API key and run
export WEATHERSTACK_API_KEY=your_api_key_here
uvicorn app.main:app --reload
```

### 3. Test the API

```bash
# Health check
curl http://localhost:8000/health

# Get weather for a city
curl "http://localhost:8000/weather?city=London"
```

### 4. OpenAPI Docs

Visit [http://localhost:8000/docs](http://localhost:8000/docs) for interactive API documentation.

## Docker

### Using Docker Compose (Recommended)

```bash
# Copy the example env file and add your API key
cp .env.example .env
# Edit .env and set WEATHERSTACK_API_KEY

# Start the service (from docker/ folder)
cd docker
docker compose up -d

# View logs
docker compose logs -f

# Stop the service
docker compose down
```

### Using Docker directly

```bash
docker build -f docker/Dockerfile -t weather-api .
docker run -p 8000:8000 -e WEATHERSTACK_API_KEY=your_key weather-api
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/weather?city={name}` | GET | Get current weather for a city |
| `/docs` | GET | OpenAPI documentation |

## Project Structure (SOLID Architecture)

```
app/
├── main.py                 # FastAPI app entry point
├── config.py               # Configuration management
├── exceptions.py           # Centralized custom exceptions
├── helpers/                # Utility functions
│   └── string_utils.py     # String normalization, sanitization
├── cache/                  # Caching abstraction (Interface Segregation)
│   ├── base.py             # Abstract cache interface
│   └── memory.py           # In-memory TTL implementation
├── clients/                # External API clients (Dependency Inversion)
│   ├── base.py             # Abstract HTTP client interface
│   └── weatherstack.py     # Weatherstack API implementation
├── models/                 # Pydantic data models
│   ├── weather.py          # Weather domain models
│   └── responses.py        # API response models
├── services/               # Business logic (Single Responsibility)
│   └── weather.py          # Weather orchestration service
└── routers/                # API endpoints (thin controllers)
    └── weather.py          # Weather endpoint
```

### SOLID Principles Applied

| Principle | Implementation |
|-----------|---------------|
| **S**ingle Responsibility | Each class has one job: Client fetches, Cache stores, Service orchestrates |
| **O**pen/Closed | Abstract base classes allow new implementations without modifying existing code |
| **L**iskov Substitution | Any cache/client implementation can replace another |
| **I**nterface Segregation | Small, focused interfaces (`CacheInterface`, `HttpClientInterface`) |
| **D**ependency Inversion | Services depend on abstractions, not concrete implementations |

## Configuration

| Environment Variable | Required | Default | Description |
|---------------------|----------|---------|-------------|
| `WEATHERSTACK_API_KEY` | ✅ | - | Your Weatherstack API key |
| `CACHE_TTL` | ❌ | 300 | Cache TTL in seconds |
| `APP_PORT` | ❌ | 8000 | Application port |

## Example Response

```json
{
  "location": {
    "name": "London",
    "country": "United Kingdom",
    "region": "City of London, Greater London",
    "lat": "51.517",
    "lon": "-0.106",
    "timezone_id": "Europe/London",
    "localtime": "2024-01-15 14:30"
  },
  "current": {
    "observation_time": "02:30 PM",
    "temperature": 12,
    "weather_descriptions": ["Partly cloudy"],
    "humidity": 76,
    "wind_speed": 15,
    "feelslike": 10
  },
  "cached": false
}
```

## Assumptions & Trade-offs

1. **In-memory caching**: Used `cachetools.TTLCache` for simplicity. For multi-instance deployments, swap to Redis using the `CacheInterface`.

2. **Free tier limitations**: Weatherstack free tier only supports HTTP. The architecture allows easy upgrade to HTTPS when needed.

3. **Single endpoint focus**: Prioritized one well-implemented endpoint over many half-baked ones.

4. **Metric units**: Defaults to Celsius/km. Could be extended via query parameter.

## Production Improvements

Given more time, I would add:

- **Unit tests** with pytest and mocking
- **Redis caching** implementation of `CacheInterface`
- **Rate limiting** middleware
- **CI/CD pipeline** with GitHub Actions
- **Structured JSON logging** for log aggregation
- **Prometheus metrics** endpoint
- **API key authentication** for the weather endpoint
