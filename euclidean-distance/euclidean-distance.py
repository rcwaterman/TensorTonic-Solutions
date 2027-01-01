import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    distance = 0
    for i in range(len(x)):
        distance += (x[i]-y[i])**2

    return distance**0.5