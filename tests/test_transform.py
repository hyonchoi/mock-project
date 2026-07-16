from src.transform import filter_by, map_fields, convert_type, pipeline, make_filter, make_map, make_convert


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


def test_pipeline_composes_transforms():
    data = [
        {"name": "alice", "age": "30"},
        {"name": "bob", "age": "25"},
        {"name": "charlie", "age": "30"},
    ]
    transforms = [
        make_convert("age", int),
        make_filter("age", 30),
        make_map({"name": "full_name"}),
    ]
    result = pipeline(data, *transforms)
    assert result == [
        {"full_name": "alice", "age": 30},
        {"full_name": "charlie", "age": 30},
    ]


def test_pipeline_empty():
    data = [{"a": 1}]
    result = pipeline(data)
    assert result is data
