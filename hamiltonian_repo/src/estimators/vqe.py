# variational estimators and ansatz builders 

import numpy as np 
from scipy.optimize import minimize
from typing import Callable, Tuple

class VQE_Estimator:
    def __init__(self, hamiltonian_matrix: np.ndarray, shots: int | None = None):
        self.hamiltonian = hamiltonian_matrix
        self.shots = shots 
    def expected_values(self, statevector: np.ndarray, rng: np.random.Generator | None = None) -> float:
        # using Dirac notation, calculate the exact energy (apply H operator to quantum state psi)
        exact_energy = float(np.real(statevector.conj().T @ self.hamiltonian @ statevector))
        if self.shots is None:
            return exact_energy
        rng = np.random.default_rng()
        # Dirac notation to find the squard value of the hamiltonian 
        ham_sq = float(np.real(statevector.conj().T @ (self.hamiltonian @ self.hamiltonian) @ statevector))
        variance = max(ham_sq - exact_energy**2, 0.0)
        std_error = np.sqrt(variance / self.shots)
        return float(rng.normal(exact_energy, std_error))
    def run(self, ansatz_function: Callable[[np.ndarray], np.ndarray], init_params: np.ndarray, method: str = "COBYLA") -> Tuple[float, np.ndarray]:
        "Optimises ansatz parameters to minimise energy consumed"
        def objective(params: np.ndarray) -> float:
            psi = ansatz_function(params)
            return self.expected_values(psi)
        result = minimize(objective, init_params, method=method)
        return float(result.fun), result.x