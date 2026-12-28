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
        """ Collects snapshots from rho_dm """
        rng = rng or np.random.default_rng()
        bases = ["X", "Y", "Z"]
        bitstrings = [format(i, f"0{self.num_qubits}b") for i in range(self.dim)] # envisioned as a 3D element of all possibilities in my mind 
        snapshots = [] # List[Tuple(str, str)]
        for _ in range(snapshots):
            basis_choice = rng.choice(bases, size=self.num_qubits) # 3 qubit system: return a 1D np array of characters
            basis_str = "".join(basis_choice)
            probs = []
            for bits in bitstrings:
                projection = np.array([[1.0]], dtype=complex) # start projection as a simple 1*1 complex scalar matrix
                for b, bit in zip(basis_choice, bits):
                    projection = np.kron(projection, self.projectors[(b, bit)])
                probs.append(np.real(np.trace(projection @ rho_dm))) # simulates quant hardware by calculating exact measurement probabilities
            probs = np.maximum(probs, 0.0) # no prob below 0.0
            probs /= np.sum(probs) # normalise array so total sum is 1.0
            outcome = bitstrings[rng.choice(self.dim, p=probs)]
            snapshots.append((basis_str, outcome)) # records the classical basis string discarding rho_dm and probs
        return snapshots
    def reconstruct_density_matrix(self, snapshots: List[Tuple(str, str)]) -> np.ndarray:
        """ Reconstructs an approx density matrix from classical shadow snapshots """
        eye2 = np.eye(2, dtype=complex)
        rho_hat = np.zeroes((self.dim, self.dim), dtype=complex)
        for basis_str, outcome_str in snapshots: # where basis_str=XYZ, outcome_str=010 (example)
            snap_map = np.array([[1.0]], dtype=complex) # basis for kronecker calculation
            for b, bit in zip(basis_str, outcome_str): # pairs the characters of same index from both strings together
                inverted_channel_qubit = 3.0 * self.projectors[(b, bit)] - eye2 # compensates for bloch sphere shrinkage by 1/3 and strips away noise
                snap_map = np.kron(snap_map, inverted_channel_qubit) # combine all inverted matrices into a joint snapshot
            rho_hat += snap_map
        return rho_hat / len(snapshots)