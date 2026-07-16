from src.transform import filter_by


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
