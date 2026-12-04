
import numpy as np

def max_backward(logits: np.ndarray, dlogit_maxes: np.ndarray) -> np.ndarray:
    N, C = logits.shape

    # Find the first maximum index in each row
    max_indices = np.argmax(logits, axis=1)

    # Initialize gradients with zeros
    dlogits = np.zeros_like(logits)

    # Route upstream gradient to the first maximum
    dlogits[np.arange(N), max_indices] = dlogit_maxes.reshape(N)

    return dlogits
