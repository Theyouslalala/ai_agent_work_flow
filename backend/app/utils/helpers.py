import json
from datetime import datetime, date
from typing import Any


def serialize_datetime(obj: Any) -> str:
    """Serialize datetime to ISO format string."""
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")


def to_json(data: Any) -> str:
    """Convert data to JSON string with datetime support."""
    return json.dumps(data, default=serialize_datetime, ensure_ascii=False)


def from_json(json_str: str) -> Any:
    """Parse JSON string to Python object."""
    return json.loads(json_str)


def truncate_string(s: str, max_length: int = 100) -> str:
    """Truncate a string to max_length, appending '...' if truncated."""
    if not s or len(s) <= max_length:
        return s
    return s[:max_length] + "..."
