# quantum phase estimation routes

from typing import Tuple 
import numpy as np 

class QuantumPhaseEstimator:
    def __init__(self, hamiltonian_matrix: np.ndarray, num_ancilla: int = 8, evolution_time: float = 1.0):
        self.hamiltonian = hamiltonian_matrix
        self.num_ancilla = num_ancilla
        self.t = evolution_time
    
    def estimate_phase(self, input_state: np.ndarray, shots: int = 1024, rng: np.random.Generator | None = None) -> Tuple[float, dict[int, int]]:
        """Projects the input state into the H eigenbasis, samples quantised phases, and converts the peak back into the main energy estimate
        """
        rng = rng or random.default_rng()
        eigenvalues, eigenvectors = np.linalg.eigh(self.hamiltonian)