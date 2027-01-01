def percent_change(series: list) -> list:
    """
    Returns the fractional change between consecutive values.
    """
    changes = []
    for i, val in enumerate(series):
        if i and series[i-1]:
            changes.append((val-series[i-1])/(series[i-1]))
        elif i and series[i-1] == 0:
            changes.append(0)
    return changes