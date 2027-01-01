# abstract hamiltonian class: Pauli strings, sparse matrices 

from __future__ import annotations 
from abc import ABC, abstractmethod 
from dataclasses import dataclass 
import numpy as np 
from scipy import sparse 
from utils.operators import pauli_string_to_matrix 

@dataclass
class PauliTerm:
    coeff: complex
    label: str 

class HamiltonianBase(ABC): 
    def __init__(self, n_qubits: int) -> None: 
        if n_qubits <= 0:
            raise ValueError("n_qubits must be a positive value.")
        self.n_qubits = n_qubits 
        self._terms = [] # form: list[PauliTerm]
    
    ### MATRIX BUILDERS ###
    def to_sparse_matrix(self) -> sparse.csr_matrix:
        """Compresses the input matrix to conserve computational space"""
        dimension = 2 ** self.n_qubits # Hilbert space dimension
        total = sparse.csr_matrix((dimension, dimension), dtype=np.complex128)
        for term in self._terms:
            total = total + (term.coeff * pauli_string_to_matrix(term.label)) # add the weight of the matrix to running total
        return total.tocsr() # convert matrix to 1D 
    def to_dense_matrix(self):
        """Converts to a regular numpy array when the function demands it (mainly np.linalg.eigvalsh)"""
        return self.to_sparse_matrix().toarray()
    
    ### PHYSICS OPERATIONS ###
    def expectation(self, state: np.ndarray) -> float: 
        """Calculates the expected projection of the input matrix over time"""
        pass
    def ground_state_energy(self) -> float: 
        """Computes all eigenvalues of H and returns the smallest one as a ground-truth reference for small systems"""
        pass
    
    @abstractmethod 
    def build_terms(self) -> None:
        """Populate self._terms for the specific physical model"""
