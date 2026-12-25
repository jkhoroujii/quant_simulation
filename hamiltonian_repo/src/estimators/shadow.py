# shadows and randomised measurements

from typing import List, Tuple
import numpy as np

class ClassicalShadowEstimator:
    " Shine a light onto the eigens from multiple sides and see what values come out of it: shape estimator essentially "
    def __init__(self, num_qubits: int):
        pass
    def sample_shadows(self, rho_dm: np.array, num_snapshots: int, rng: np.random.Generator | None = None) -> List[Tuple(str, str)]:
        pass
    def reconstruct_density_matrix(self, snapshots: List[Tuple(str, str)]) -> np.ndarray:
        pass