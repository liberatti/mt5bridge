from typing import Any, Dict, Optional, Tuple

from flask import Response, jsonify, request


def response_error(
    msg: str = "Bad Request", details: str = "", code: int = 400
) -> Tuple[Response, int]:
    """Returns a generic error JSON response.

    Args:
        msg (str): Error message. Defaults to "Bad Request".
        details (str): Detailed error description. Defaults to "".
        code (int): HTTP status code. Defaults to 400.

    Returns:
        tuple: (JSON response, status code)
    """
    return (
        jsonify(
            {
                "message": msg,
                "code": code,
                "details": details,
                "url": request.url,
                "method": request.method,
            }
        ),
        code,
    )


def response_error_401(
    msg: str = "Not authenticated", details: str = ""
) -> Tuple[Response, int]:
    """Returns a standard 401 Unauthorized JSON response.

    Args:
        msg (str): Error message. Defaults to "Not authenticated".
        details (str): Detailed error description. Defaults to "".

    Returns:
        tuple: (JSON response, status code 401)
    """
    return (
        jsonify(
            {
                "message": msg,
                "code": 401,
                "details": details,
                "url": request.url,
                "method": request.method,
            }
        ),
        401,
    )


def response_error_403(message: str = "Not authorized") -> Tuple[Response, int]:
    """Returns a standard 403 Forbidden JSON response.

    Args:
        message (str): Error message. Defaults to "Not authorized".

    Returns:
        tuple: (JSON response, status code 403)
    """
    return (
        jsonify(
            {
                "message": message,
                "code": 403,
                "url": request.url,
                "method": request.method,
            }
        ),
        403,
    )


def response_error_500(
    msg: str, code: int = 500, details: str = ""
) -> Tuple[Response, int]:
    """Returns a standard 500 Internal Server Error JSON response.

    Args:
        msg (str): Error message.
        code (int): HTTP status code. Defaults to 500.
        details (str): Detailed error description. Defaults to "".

    Returns:
        tuple: (JSON response, status code 500)
    """
    return (
        jsonify(
            {
                "message": msg,
                "details": details,
                "code": code,
                "url": request.url,
                "method": request.method,
            }
        ),
        500,
    )


def response_ok(desc: str) -> Tuple[Response, int]:
    """Returns a generic successful JSON response.

    Args:
        desc (str): Message to include in the response.

    Returns:
        tuple: (JSON response, status code 200)
    """
    return (
        jsonify({"message": desc, "code": 200}),
        200,
    )


def response_data(
    o: Any,
    schema: Optional[Any] = None,
    headers: Optional[Dict[str, str]] = None,
    status_code: int = 200,
) -> Tuple[Response, int, Dict[str, str]]:
    """Returns a JSON response containing a single data object.

    Args:
        o (object): The data object to return.
        schema (marshmallow.Schema, optional): Schema for serialization. Defaults to None.
        headers (dict, optional): Custom headers. Defaults to None.
        status_code (int, optional): HTTP status code. Defaults to 200.

    Returns:
        tuple: (JSON response, status code, headers)
    """
    if schema:
        return jsonify(schema.dump(o)), status_code, (headers or {})
    return jsonify(o), status_code, (headers or {})
