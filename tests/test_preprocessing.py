import pytest
from datetime import date

from src.preprocessing import detect_missing_values
from src.preprocessing import calculate_data_completeness
from src.preprocessing import is_valid_streamflow
from src.preprocessing import detect_missing_dates
from src.preprocessing import interpolate_missing_values

@pytest.mark.parametrize("readings, expected", [
    ([100, None, 80, None], [1,3]),
    ([10, 20, 30], []),
    ([None, None, None], [0, 1, 2]),
    ([], []),
    ([0, None, 0], [1]),
    ([None, 10, 20, None], [0, 3]),
    ([12.5, None, 15.5], [1]),
])

def test_missing_values(readings, expected):
    result = detect_missing_values(readings)
    assert result == expected

def test_missing_values_preserves_data():
    readings = [200, None, None, 70]
    origin_readings = readings.copy()
    detect_missing_values(origin_readings)
    detect_missing_values(readings)
    assert origin_readings == readings

@pytest.mark.parametrize("readings, expected", [
    ([100, 200, 300], 100.0),
    ([100, None, 300, None], 50.0),
    ([None, None, None], 0.0),
    ([0, 0, 0], 100.0),
    ([0, None, 100, 200], 75.0),
    ([100, None, 200], 200/3),
])

def test_valid_dataset(readings, expected):
    result = calculate_data_completeness(readings)
    assert result == pytest.approx(expected)

@pytest.mark.parametrize("readings", [
    ([])
])
def test_invalid_dataset(readings):
    with pytest.raises(ValueError):
        calculate_data_completeness(readings)

@pytest.mark.parametrize("reading, expected", [
    (100, True),
    (120.5, True),
    (0, True),
    (0.0, True),
    (-50, False),
    (None, False),
    ("100", False),
    ("Water", False),
    (True, False),
    (False, False),
    (float("inf"), False),
    (float("-inf"), False),
    (float("nan"), False),
])

def test_valid_streamflow_data(reading, expected):
    result = is_valid_streamflow(reading)
    assert result is expected

@pytest.mark.parametrize("dates, expected", [
    ([], []),
    ([date(2026, 1, 1)], []),
    ([date(2026, 1, 1), date(2026, 1, 2), date(2026, 1, 3)], []),
    ([date(2026, 1, 1), date(2026, 1, 3)], [date(2026, 1, 2)]),
    ([date(2026, 1, 1), date(2026, 1, 5)], [date(2026, 1, 2), date(2026, 1, 3), date(2026, 1, 4)] ),
    ([date(2026, 1, 1), date(2026, 1, 4), date(2026, 1, 7)], [date(2026, 1, 2), date(2026, 1, 3), date(2026, 1, 5), date(2026, 1, 6)]),
    ([date(2026, 1, 30), date(2026, 2, 2)], [date(2026, 1, 31), date(2026, 2, 1)]),
    ([date(2026, 12, 30), date(2027, 1, 2)], [date(2026, 12, 31), date(2027, 1, 1)]),
    ([date(2024, 2, 28), date(2024, 3, 1)], [date(2024, 2, 29)]),
    ([date(2026, 2, 28), date(2026, 3, 1)], [])
])

def test_date_missing(dates, expected):
    result = detect_missing_dates(dates)
    assert result == expected

@pytest.mark.parametrize("original, interpolated", [
    ([100, None, 200], [100, 150, 200]),
    ([100, None, None, 160], [100, 120, 140, 160]),
    ([200, None, None, 140], [200, 180, 160, 140]),
    ([100, None, 100], [100, 100, 100]),
    ([0, None, 100], [0, 50, 100]),
    ([None, 100, 200], [None, 100, 200]),
    ([100, 200, None], [100, 200, None]),
    ([None, None, None], [None, None, None]),
    ([100, None, 50, None, 0], [100, 75, 50, 25, 0]),
    ([100], [100]),
    ([10, 20, 30], [10, 20, 30]),
    ([], [])
])

def test_interpolated_values(original, interpolated):
    result = interpolate_missing_values(original)
    assert result == interpolated

def test_interpolated_preserves_original():
    readings = [100, None, 200]
    original = readings.copy()

    interpolate_missing_values(readings)

    assert readings == original


def test_interpolated_returns_new_list():
    readings = [100, 150, 200]

    result = interpolate_missing_values(readings)

    assert result is not readings