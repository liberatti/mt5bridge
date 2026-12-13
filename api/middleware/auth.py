import os
import traceback
from functools import wraps
from typing import Any, Callable, List, Optional

import jwt
from flask import current_app, has_app_context, request

import middleware.config as base_config
from middleware.jwt_manager import JWTManager
from middleware.response import (
    response_error_401,
    response_error_403,
    response_error_500,
)


def has_any_authority(
    authorities: Optional[List[str]] = None, _internal: bool = False
) -> Callable:
    """Decorator to check if the user has any of the required authorities.

    Args:
        authorities (list, optional): List of required authority strings. Defaults to None.
        _internal (bool, optional): Whether to allow internal API key access. Defaults to False.

    Returns:
        Callable: The decorated function or an error response (401/403).
    """

    def wrapper(fn: Callable) -> Callable:
        @wraps(fn)
        def decorator(*args: Any, **kwargs: Any) -> Any:
            security_enabled = True
            if has_app_context() and "SECURITY_ENABLED" in current_app.config:
                security_enabled = current_app.config["SECURITY_ENABLED"]
            else:
                security_enabled = base_config.get(
                    "SECURITY_ENABLED", os.environ.get("SECURITY_ENABLED", True)
                )

            if isinstance(security_enabled, str):
                security_enabled = security_enabled.lower() in (
                    "true",
                    "1",
                    "t",
                    "yes",
                    "on",
                )

            if not security_enabled:
                return fn(*args, **kwargs)

            if _internal:
                api_key = None
                if has_app_context() and "API_KEY" in current_app.config:
                    api_key = current_app.config["API_KEY"]
                else:
                    api_key = base_config.get("API_KEY", os.environ.get("API_KEY"))

                if api_key and api_key == request.headers.get("x-api-key"):
                    return fn(*args, **kwargs)

            authorized = False
            try:
                jwt_mgr = JWTManager.get_current_instance()
                token = jwt_mgr.get_token_from_request()
                if token:
                    payload = jwt_mgr.decode(token)
                    if any(
                        a in payload.get("authorities", []) for a in (authorities or [])
                    ):
                        authorized = True
            except jwt.ExpiredSignatureError:
                return response_error_401(
                    msg="Expired authorization", details=traceback.format_exc()
                )
            except Exception as e2:
                return response_error_401(msg=str(e2), details=traceback.format_exc())

            if not authorized:
                return response_error_403(message="Invalid authorization")

            try:
                return fn(*args, **kwargs)
            except Exception as e:
                return response_error_500(msg=str(e), details=traceback.format_exc())

        return decorator

    return wrapper
