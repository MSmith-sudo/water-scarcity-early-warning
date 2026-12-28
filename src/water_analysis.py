def calculate_average_streamflow(readings: list[float]) -> float:
    """
    Calculate the average stream flow.

    Args:
        readings: The list of all the stream flow readings.
    
    Returns:
        The average of the sum of the stream flow readings divided by the total amount of stream flow readings.
        It returns -1 if the list is empty or equal to 0.
    """
    if len(readings) == 0:
        return -1
    return sum(readings)/len(readings)

def count_low_flow_days(readings: list[float], threshold: float) -> int:
    """
    Counts the total amount of low stream flow days if they are below the specified threshold.

    Args:
        readings: The list of all stream flow readings over the course of the specified amount of days.
        threshold: The specified cutoff number that decides whether a stream flow count gets added to the total counter.

    Returns:
        The total number of low stream flow days in which the number did not cross or come equal to the threshold.
    """
    low_flow_days = 0
    for reading in readings:
        if reading < threshold:
            low_flow_days += 1
    return low_flow_days

def longest_low_flow_streak(readings: list[float], threshold: float) -> int:
    """
    Stores a current and longest standing counter in which the function accesses the array and each time the value is less than the threshold, it gets added to the current counter. If the current counter is greater than the longest standing counter, it the current counter becomes the newest longest counter. Further more, if we ecnounter a number/value that is higher than the threshold, we reset our current counter to 0."

    Args:
        readings: The list of all stream flow readings. 
        threshold: The cutoff integer in which determines whether the current counter gets added to or reset.

    Returns:
        Returns the longest standing streak of stream flow readings that do not exceed nor match the threshold.
    """
    longest = 0
    current = 0
    for reading in readings:
        if reading < threshold:
            current += 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest

def calculate_percentage_change(previous: float, current: float) -> float:
    """
    Calculate the percentage change between two streamflow measurements.

    Args:
        previous: The baseline streamflow measurement.
        current: The current streamflow measurement.

    Returns:
        The percentage increase or decrease relative to the baseline.
    
    Raises:
        ValueError: If the previous streamflow measurement is zero.
    """
    if previous == 0:
        raise ValueError("Cannot calculate percentage change when previous streamflow is zero.")
    return ((current - previous)/previous) * 100