import math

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
    
