from typing import Any, Dict, List


def filter_by(data: List[Dict[str, Any]], field: str, value: Any) -> List[Dict[str, Any]]:
    """Filter records where field equals value."""
    return [record for record in data if record.get(field) == value]
