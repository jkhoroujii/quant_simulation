# variational estimators and ansatz builders

import numpy as np 
from scipy.optimize import minimize
from typing import Callable, Tuple

class VQE_Estimator:
    def __init__(self, hamiltonian_matrix: np.ndarray, shots: int | None = None):
        self.hamiltonian = hamiltonian_matrix
        self.shots = shots 
    def expected_value(self, statevector: np.ndarray, range: np.random.Generator | None = None) -> float:
        pass
    def run(self, ansatz_function: Callable[[np.ndarray], np.ndarray], init_params: np.ndarray, method: str = "COBYLA") -> Tuple[float, np.ndarray]:
        pass
    def objective(params: np.ndarray) -> float:
        pass