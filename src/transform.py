from typing import Any, Dict, List


def filter_by(data: List[Dict[str, Any]], field: str, value: Any) -> List[Dict[str, Any]]:
    """Filter records where field equals value."""
    return [record for record in data if record.get(field) == value]


def map_fields(data: List[Dict[str, Any]], field_map: Dict[str, str]) -> List[Dict[str, Any]]:
    """Rename fields according to field_map (old_name -> new_name)."""
    result = []
    for record in data:
        new_record = {}
        for key, value in record.items():
            new_key = field_map.get(key, key)
            new_record[new_key] = value
        result.append(new_record)
    return result
