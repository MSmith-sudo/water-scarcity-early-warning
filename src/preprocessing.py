import math
from datetime import date, timedelta

def detect_missing_values(readings: list[float | None] ) -> list[int]:
    """
    Detect and record the indexes of the missing measurements.

    Args:
        readings: The list of all stream flow readings.
    
    Returns:
        missing_indices: The list of indexes in which we are missing a streamflow measurement.
    """
    missing_indices = []
    for i, reading in enumerate(readings):
        if reading is None:
            missing_indices.append(i)
    return missing_indices

def calculate_data_completeness(readings: list[float | None] ) -> float:
    """
    Calculates the percentage of available streamflow measurements.

    Args:
        readings: A list of all stream flow readings.
    
    Return:
        Returns the percetange of available streamflow from the available streamflow measurements.
    """
    if len(readings) == 0:
        raise ValueError("Cannot calculate completeness for an empty dataset.")
    available_measurements = 0
    for reading in readings:
        if reading is not None:
            available_measurements += 1
    return available_measurements/len(readings) * 100

def is_valid_streamflow(reading: object) -> bool:
    """
    Determine whether a streamflow measurement is valid.
    Args:
        reading: The measurement to evaluate.
    
    Returns:
        True if the measurement is a finite, nonnegative integer or float, excluding Boolean values.
        Otherwise, False.
    """
    if isinstance(reading, bool):
        return False
    if not isinstance(reading, (int, float)):
        return False
    if isinstance(reading, float) and not math.isfinite(reading):
        return False
    if reading < 0:
        return False
    return True

def detect_missing_dates(dates: list[date]) -> list[date]:
    """
    Identify missing calendar dates between consecutive observations.

    Args:
        dates: A chronologically sorted list of unique observation dates, assuming daily measurements.
    
    Returns:
    A chronological list of missing dates between the earliest and latest supplied observations.
    """
    missing_dates = []

    for i in range(len(dates) - 1):
        current = dates[i]
        following = dates[i + 1]
        difference = (following - current).days

        if difference > 1:
            for offset in range(1, difference):
                missing_date = current + timedelta(days=offset)
                missing_dates.append(missing_date)
    return missing_dates

def interpolate_missing_values(readings: list[float | None] ) -> list[float | None]:
    """
    Estimate missing streamflow measurements using linear interpolation.

    Args:
        readings: Equally spaced streamflow measurements, where None represents a missing observation.
    
    Returns:
        A new list containing interpolated measurements while preserving leading and trailing missing values.
    """
    interpolated = readings.copy()
    previous = None

    for i, reading in enumerate(readings):
        if reading is None:
            continue

        if previous is not None and i - previous > 1:
            intervals = i - previous
            difference = reading - readings[previous]
            rate_of_change = difference/intervals

            for offset in range(1, intervals):
                estimated_value = readings[previous] + (rate_of_change * offset)
                interpolated[previous + offset] = estimated_value
        previous = i
        
    return interpolated




    
