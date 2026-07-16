from typing import Any, Callable, Dict, List, Type


def filter_by(data: List[Dict[str, Any]], field: str, value: Any) -> List[Dict[str, Any]]:
    """Filter records where field equals value."""
    return [record for record in data if record.get(field) == value]


def map_fields(data: List[Dict[str, Any]], field_map: Dict[str, str]) -> List[Dict[str, Any]]:
    """Rename fields according to field_map (old_name -> new_name)."""
    return [{field_map.get(key, key): value for key, value in record.items()} for record in data]


def convert_type(
    data: List[Dict[str, Any]], field: str, target_type: Type[Any]
) -> List[Dict[str, Any]]:
    """Convert the value of a field to target_type in each record.

    Records where the field is missing are kept unchanged.
    Records where conversion raises an exception are kept unchanged.
    """
    result = []
    for record in data:
        if field not in record:
            result.append(dict(record))
            continue
        try:
            result.append({**record, field: target_type(record[field])})
        except Exception:
            result.append(dict(record))
    return result


def make_filter(field: str, value: Any) -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Create a filter transformation function."""
    return lambda data: filter_by(data, field, value)


def make_map(field_map: Dict[str, str]) -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Create a field mapping transformation function."""
    return lambda data: map_fields(data, field_map)


def make_convert(
    field: str, target_type: Type[Any]
) -> Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]:
    """Create a type conversion transformation function."""
    return lambda data: convert_type(data, field, target_type)


def pipeline(
    data: List[Dict[str, Any]],
    *transforms: Callable[[List[Dict[str, Any]]], List[Dict[str, Any]]]
) -> List[Dict[str, Any]]:
    """Apply a sequence of transformations to data."""
    result = data
    for transform in transforms:
        result = transform(result)
    return result
