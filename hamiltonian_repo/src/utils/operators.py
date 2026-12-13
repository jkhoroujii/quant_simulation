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
    """Convert Pauli string (len= no qubits) into a (2^n, 2^n) matrix: np.ndarray with dtype=complex128"""
    cleaned_str = pauli_str.strip().upper()
    if not cleaned_str:
        raise ValueError("Pauli string cannot be empty.")
    matrices = []
    for char in cleaned_str:
        if char not in PAULI_MAP:
            raise ValueError(f"Invalid Pauli character in {pauli_str}. Use only I, X, Y, Z.")
        matrices.append(PAULI_MAP[char])
    return reduce(np.kron, matrices)