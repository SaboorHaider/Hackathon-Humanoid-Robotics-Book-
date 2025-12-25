"""
Environment variable loading and validation module
"""
import os
from typing import Optional


def get_env_variable(var_name: str, default_value: Optional[str] = None) -> str:
    """
    Get an environment variable or return a default value.

    Args:
        var_name: Name of the environment variable
        default_value: Default value to return if variable is not set

    Returns:
        Value of the environment variable or default value

    Raises:
        ValueError: If the environment variable is not set and no default is provided
    """
    value = os.getenv(var_name, default_value)
    if value is None:
        raise ValueError(f"Environment variable {var_name} is not set and no default provided")
    return value


def get_env_bool(var_name: str, default_value: bool = False) -> bool:
    """
    Get a boolean environment variable.

    Args:
        var_name: Name of the environment variable
        default_value: Default value to return if variable is not set

    Returns:
        Boolean value of the environment variable
    """
    value = os.getenv(var_name, str(default_value)).lower()
    return value in ("true", "1", "yes", "on")


def get_env_int(var_name: str, default_value: int = 0) -> int:
    """
    Get an integer environment variable.

    Args:
        var_name: Name of the environment variable
        default_value: Default value to return if variable is not set

    Returns:
        Integer value of the environment variable
    """
    try:
        return int(os.getenv(var_name, str(default_value)))
    except ValueError:
        raise ValueError(f"Environment variable {var_name} must be an integer")


def get_env_float(var_name: str, default_value: float = 0.0) -> float:
    """
    Get a float environment variable.

    Args:
        var_name: Name of the environment variable
        default_value: Default value to return if variable is not set

    Returns:
        Float value of the environment variable
    """
    try:
        return float(os.getenv(var_name, str(default_value)))
    except ValueError:
        raise ValueError(f"Environment variable {var_name} must be a float")