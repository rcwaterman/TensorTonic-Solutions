def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    stopwords = set(stopwords)
    return [tok for tok in tokens if tok not in stopwords]