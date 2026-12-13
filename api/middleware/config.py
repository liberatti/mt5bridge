from datetime import timezone
from typing import Any, Optional

_config: dict[str, Any] = {
    "DATETIME_FMT": "%Y-%m-%dT%H:%M:%S.%fZ",
    "TZ": timezone.utc,
    "SECURITY_ENABLED": True,
    "API_KEY": None,
    "JWT_AUD": "app",
    "JWT_SECRET_KEY": "dev",
    "JWT_EXPIRE": 1800,
    "LOGLEVEL": "INFO",
}


def init(overrides: Optional[dict[str, Any]] = None) -> None:
    """Initializes the configuration with optional overrides.

    Args:
        overrides (dict, optional): A dictionary of configuration keys and values to override.
    """
    if overrides:
        _config.update(overrides)


def get(key: str, default: Any = None) -> Any:
    """Retrieves a configuration value by its key.

    Args:
        key (str): The configuration key.
        default (Any, optional): The default value to return if the key is not found.

    Returns:
        Any: The configuration value or the default.
    """
    return _config.get(key, default)


def has(key: str) -> bool:
    """Checks if a configuration key exists.

    Args:
        key (str): The configuration key to check.

    Returns:
        bool: True if the key exists, False otherwise.
    """
    return key in _config
