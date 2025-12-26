# Weather API

A production-ready FastAPI service that fetches current weather data using the [Weatherstack API](https://weatherstack.com).

## Features

- 🌤️ **Current weather lookup** by city name
- ⚡ **TTL-based caching** (5 minutes default) to reduce API calls
- 📚 **OpenAPI documentation** at `/docs`
- 🐳 **Docker support** for containerized deployment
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
# Edit .env and add your WEATHERSTACK_API_KEY

# Start the service
docker compose up -d

# View logs
docker compose logs -f

# Stop the service
docker compose down
```

### Using Docker directly

```bash
# Build the image
docker build -t weather-api .

# Run the container
docker run -p 8000:8000 -e WEATHERSTACK_API_KEY=your_key weather-api
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Health check |
| `/weather?city={name}` | GET | Get current weather for a city |
| `/docs` | GET | OpenAPI documentation |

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

## Configuration

| Environment Variable | Required | Default | Description |
|---------------------|----------|---------|-------------|
| `WEATHERSTACK_API_KEY` | ✅ | - | Your Weatherstack API key |
| `CACHE_TTL` | ❌ | 300 | Cache TTL in seconds |

## Assumptions & Trade-offs

1. **In-memory caching**: Used `cachetools.TTLCache` for simplicity. For production at scale with multiple instances, Redis would be preferred.

2. **Free tier limitations**: Weatherstack free tier only supports HTTP (not HTTPS) and has request limits. The API handles rate limiting errors gracefully.

3. **Single endpoint focus**: Prioritized one well-implemented endpoint over many half-baked ones.

4. **Metric units**: Defaults to metric (Celsius, km/h). Could be made configurable per-request.

## Production Improvements

Given more time, I would add:

- **Redis caching** for distributed deployments
- **Rate limiting** to protect against abuse
- **Unit tests** with pytest and httpx mocking
- **CI/CD pipeline** with GitHub Actions
- **Structured logging** with JSON output for log aggregation
- **Metrics** with Prometheus integration
- **HTTPS enforcement** (requires paid Weatherstack plan)
- **API key authentication** for the weather endpoint

## Project Structure

```
├── app/
│   ├── main.py           # FastAPI app entry point
│   ├── config.py         # Configuration management
│   ├── models.py         # Pydantic models
│   ├── services/
│   │   └── weather.py    # Weatherstack API client
│   └── routers/
│       └── weather.py    # Weather endpoint
├── requirements.txt
├── Dockerfile
└── README.md
```
