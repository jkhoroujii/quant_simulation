# Pauli matrices, tensor products, sparse builders

from functools import reduce
import numpy as np

# fundamental pauli gates
PAULI_I = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=np.complex128)
PAULI_X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
PAULI_Y = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
PAULI_Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)

PAULI_MAP = {
    "I": PAULI_I, 
    "X": PAULI_X,
    "Y": PAULI_Y, 
    "Z": PAULI_Z
}

def pauli_string_to_matrix(pauli_str: str) -> np.ndarray:
    pass