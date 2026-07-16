from src.transform import filter_by, map_fields, convert_type


def test_filter_by_exact_match():
    data = [
        {"name": "alice", "age": 30},
        {"name": "bob", "age": 25},
        {"name": "charlie", "age": 30},
    ]
    result = filter_by(data, "age", 30)
    assert result == [
        {"name": "alice", "age": 30},
        {"name": "charlie", "age": 30},
    ]


def test_filter_by_no_match():
    data = [{"name": "alice", "age": 30}]
    result = filter_by(data, "age", 99)
    assert result == []


def test_filter_by_empty():
    result = filter_by([], "age", 30)
    assert result == []


def test_map_fields_rename():
    data = [{"name": "alice", "age": 30}]
    field_map = {"name": "full_name", "age": "years"}
    result = map_fields(data, field_map)
    assert result == [{"full_name": "alice", "years": 30}]


def test_map_fields_partial():
    data = [{"a": 1, "b": 2}]
    result = map_fields(data, {"a": "x"})
    assert result == [{"x": 1, "b": 2}]


def test_map_fields_empty_map():
    data = [{"a": 1}]
    result = map_fields(data, {})
    assert result == [{"a": 1}]


def test_convert_type_string_to_int():
    data = [{"value": "42"}, {"value": "7"}]
    result = convert_type(data, "value", int)
    assert result == [{"value": 42}, {"value": 7}]


def test_convert_type_missing_field():
    data = [{"other": "42"}]
    result = convert_type(data, "value", int)
    assert result == [{"other": "42"}]
