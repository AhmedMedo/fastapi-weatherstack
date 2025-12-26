"""String utility functions."""

import re


def normalize_city_name(city: str) -> str:
    """
    Normalize city name for consistent cache key generation.

    Args:
        city: Raw city name input.

    Returns:
        Normalized lowercase city name with trimmed whitespace.
    """
    return city.strip().lower()


def sanitize_input(text: str) -> str:
    """
    Sanitize user input by removing potentially harmful characters.

    Args:
        text: Raw user input.

    Returns:
        Sanitized text with only alphanumeric, spaces, and common punctuation.
    """
    # Allow letters, numbers, spaces, commas, periods, and hyphens
    sanitized = re.sub(r"[^\w\s,.\-]", "", text, flags=re.UNICODE)
    return sanitized.strip()


def truncate_string(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Truncate a string to a maximum length.

    Args:
        text: String to truncate.
        max_length: Maximum length before truncation.
        suffix: String to append when truncated.

    Returns:
        Truncated string with suffix if it exceeded max_length.
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix
