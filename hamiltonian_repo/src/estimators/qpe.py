# quantum phase estimation routes

from typing import Tuple 
import numpy as np 

class QuantumPhaseEstimator:
    def __init__(self, hamiltonian_matrix: np.ndarray, num_ancilla: int = 8, evolution_time: float = 1.0):
        self.hamiltonian = hamiltonian_matrix
        self.num_ancilla = num_ancilla
        self.t = evolution_time  
    
    def estimate_phase():
        """Projects the input state into the H eigenbasis, samples quantised phases, and converts the peak back into the main energy estimate
        """
        pass