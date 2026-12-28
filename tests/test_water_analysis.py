import pytest

from src.water_analysis import(
    calculate_average_streamflow,
    count_low_flow_days,
    longest_low_flow_streak,
    calculate_percentage_change
)

def test_average_normal():
   readings = [10, 20, 30]
   expected = 20.0

   result = calculate_average_streamflow(readings)

   assert result == expected

def test_average_empty():
    readings = []
    expected = -1

    result = calculate_average_streamflow(readings)

    assert result == expected

def test_average_single():
    readings = [50]
    expected = 50.0

    result = calculate_average_streamflow(readings)

    assert result == expected

def test_average_zeros():
    readings = [0, 0, 0]
    expected = 0.0

    result = calculate_average_streamflow(readings)

    assert result == expected

def test_average_decimals():
    readings = [12.5, 15.5, 20.0]
    expected = 16.0

    result = calculate_average_streamflow(readings)

    assert result == expected

@pytest.mark.parametrize("readings, threshold, expected", [
    ([120, 95, 80, 75, 110], 100, 3),
    ([100, 100, 100], 100, 0),
    ([10, 20, 30], 50, 3),
    ([], 100, 0),
    ([0, 10, 0, 20], 10, 2),
    ([99.9, 100.0, 100.1], 100, 1),
])

def test_count_low_flow_days(readings, threshold, expected):
    result = count_low_flow_days(readings, threshold)
    assert result == expected

@pytest.mark.parametrize("readings, threshold, expected", [
    ([50, 60, 110, 70, 80, 90], 100, 3),
    ([100, 100, 100], 100, 0),
    ([10, 20, 30, 40], 50, 4),
    ([], 100, 0),
    ([10, 20, 30, 100, 40], 100, 3),
    ([10, 100, 10, 100, 10], 100, 1),
    ([50, 60, 100, 70, 80], 100, 2),
    ([110, 120, 130], 100, 0),
])

def test_longest_low_flow_streak(readings, threshold, expected):
    result = longest_low_flow_streak(readings, threshold)
    assert result == expected

@pytest.mark.parametrize("previous, current, expected", [
    (100, 150, 50.0),
    (200, 150, -25.0),
    (100, 100, 0.0),
    (50, 100, 100.0),
    (100, 0, -100.0),
    (75, 100, 33.3333333333333333333333333),
    (0.1, 0.3, 200.0),
])

def test_calculate_percentage_change(previous, current, expected):
    result = calculate_percentage_change(previous, current)
    assert result == pytest.approx(expected)

@pytest.mark.parametrize("previous, current", [
    (0, 100),
    (0, 0),
    (0, 50.5),
])

def test_percentage_change_zero_previous(previous, current):
    with pytest.raises(ValueError):
        calculate_percentage_change(previous, current)