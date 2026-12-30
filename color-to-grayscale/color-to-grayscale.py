def color_to_grayscale(image: list) -> list:
    """
    Returns the luminance value of every RGB pixel.
    """
    for i, row in enumerate(image):
        for j, column in enumerate(row):
            gray = 0.299*column[0] + 0.587*column[1] + 0.114*column[2]
            image[i][j] = gray

    return image