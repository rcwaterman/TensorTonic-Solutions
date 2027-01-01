import numpy as np

def bag_of_words_vector(tokens: list, vocab: list) -> np.ndarray:
    """
    Returns a NumPy array with length len(vocab).
    """
    output = [0]*len(vocab)
    for i, word in enumerate(vocab):
        for tok in tokens:
            if word == tok:
                output[i]+=1

    return output