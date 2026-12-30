import math

def gaussian_kernel(size: int, sigma: float) -> list:
    """
    Returns a square two-dimensional list.
    """
    #Get center coordinate
    center = size // 2 
    matrix = [[0 for _ in range(size)] for _ in range(size)]
    total = 0
    
    for row in range (size):
        for column in range(size):
            unnormalized_weight = compute_weight(abs(column - center), abs(row - center), sigma)
            total+=unnormalized_weight
            matrix[row][column] = unnormalized_weight

    matrix = [[i/total for i in row] for row in matrix]

    return matrix

def compute_weight(x_offset: int, y_offset: int, sigma: float) -> float:
    """
    Compute the weith of a given position.
    """
    
    return math.exp(-(x_offset**2 + y_offset**2)/(2*sigma**2))