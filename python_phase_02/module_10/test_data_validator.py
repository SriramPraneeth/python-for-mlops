from data_validator import DataValidator
import pytest

schema = {
    "name": {"type": str, "required": True},
    "age": {"type": int, "required": True, "min": 18, "max": 65},
    "salary": {"type": int, "required": True, "min": 0},
}


@pytest.mark.parametrize(
    "data",
    [
        [{"name": "Rahul", "age": 25, "salary": 50000}],
        [
            {"name": "Priya", "age": 30, "salary": 75000},
            {"name": "Arjun", "age": 28, "salary": 60000},
        ],
    ],
)
def test_valid_data(data):
    validator = DataValidator(schema)
    assert validator.validate(data) is True


@pytest.mark.parametrize(
    "data",
    [
        [{"name": "Rahul", "age": 25}],
        [{"name": "Priya", "salary": 75000}],
        [{"age": 28, "salary": 60000}],
    ],
)
def test_missing_field(data):
    validator = DataValidator(schema)
    assert validator.validate(data) is False


@pytest.mark.parametrize(
    "data",
    [
        [{"name": 123, "age": 25, "salary": 50000}],
        [{"name": "Priya", "age": "30", "salary": 75000}],
        [{"name": "Arjun", "age": 28, "salary": "60000"}],
    ],
)
def test_invalid_types(data):
    validator = DataValidator(schema)
    assert validator.validate(data) is False


@pytest.mark.parametrize(
    "data",
    [
        [{"name": "Rahul", "age": 17, "salary": 50000}],
        [{"name": "Priya", "age": 66, "salary": 75000}],
        [{"name": "Arjun", "age": 28, "salary": -1000}],
    ],
)
def test_invalid_ranges(data):
    validator = DataValidator(schema)
    assert validator.validate(data) is False


@pytest.mark.parametrize(
    "data",
    [
        [
            {"name": "Rahul", "age": 25, "salary": 50000},
            {"name": "Priya", "age": 30, "salary": 75000},
            {"name": "Arjun", "age": 17, "salary": 60000},
        ],
        [
            {"name": "Rahul", "age": 25, "salary": 50000},
            {"name": "Priya", "age": 30},
            {"name": "Arjun", "age": 28, "salary": 60000},
        ],
    ],
)
def test_mixed_data(data):
    validator = DataValidator(schema)
    assert validator.validate(data) is False
