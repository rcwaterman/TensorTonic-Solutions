import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = 0 for an empty batch. Otherwise use max_len or, if omitted, the longest sequence length.
    """
    if len(seqs):
        # Set max_len. Derive it if it was None
        max_len = max_len if max_len is not None else max(len(row) for row in seqs)
    
        # Truncate all of the sequences to max_len or pad to max_len
        for i, seq in enumerate(seqs):
            if len(seq) > max_len:
                seqs[i] = seq[:max_len]
            elif len(seq) < max_len:
                pad = [pad_value]*(max_len-len(seq))
                seq.extend(pad)
    
        return np.asarray(seqs, dtype=int)
    else:
        return np.array([], dtype=int).reshape((0,0))