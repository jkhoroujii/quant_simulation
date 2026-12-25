# shadows and randomised measurements

from typing import List, Tuple
import numpy as np

class ClassicalShadowEstimator:
    " Shine a light onto the eigens from multiple sides and see what values come out of it: shape estimator essentially "
    def __init__(self, num_qubits: int):
        self.num_qubits = num_qubits
        self.dimension = 2 ** num_qubits
        self.projectors = {
            ("Z", "0"): np.array([[1, 0], [0, 0]], dtype=complex),
            ("Z", "1"): np.array([[0, 0], [0, 1]], dtype=complex),
            ("X", "0"): 0.5 * np.array([[1, 1], [1, 1]], dtype=complex), 
            ("X", "1"): 0.5 * np.array([[1, -1], [-1, 1]], dtype=complex), 
            ("Y", "0"): 0.5 * np.array([[1, -1j], [1j, 1]], dtype=complex), 
            ("Y", "1"): 0.5 * np.array([[1, 1j], [-1j, 1]], dtype=complex)
        }
    def sample_shadows(self, rho_dm: np.array, num_snapshots: int, rng: np.random.Generator | None = None) -> List[Tuple(str, str)]:
        pass
    def reconstruct_density_matrix(self, snapshots: List[Tuple(str, str)]) -> np.ndarray:
        pass