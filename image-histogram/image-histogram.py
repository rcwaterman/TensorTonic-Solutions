def image_histogram(image: list) -> list:
    """
    Returns a list of intensity and count pairs.
    """
    val_counts = {}
    for row in image:
        for pixel in row:
            if pixel in val_counts:
                val_counts[pixel]+=1
            else:
                val_counts[pixel]=1
    result = []
    for key in sorted(val_counts.keys()):
        result.append([key, val_counts[key]])

    return result