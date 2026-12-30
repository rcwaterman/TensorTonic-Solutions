import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    result = {"variance": None, "standard_deviation": None}
    mean = sum(x) / len(x)

    variance = 0
    for val in x:
        variance+=(val-mean)**2

    variance = variance / (len(x)-1)
    stdev = variance**0.5
    result["variance"], result["standard_deviation"] = variance, stdev
    return result