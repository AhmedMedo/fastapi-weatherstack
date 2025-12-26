"""Abstract HTTP client interface."""

from abc import ABC, abstractmethod
from typing import Any


class HttpClientInterface(ABC):
    """Abstract base class for HTTP API clients."""

    @abstractmethod
    async def get(
        self,
        endpoint: str,
        params: dict[str, Any] | None = None,
        timeout: float = 10.0,
    ) -> dict[str, Any]:
        """
        Make a GET request to the API.

        Args:
            endpoint: API endpoint path.
            params: Query parameters.
            timeout: Request timeout in seconds.

        Returns:
            Parsed JSON response.

        Raises:
            ExternalServiceError: If the request fails.
        """
        pass

    @abstractmethod
    async def close(self) -> None:
        """Close the HTTP client and release resources."""
        pass
