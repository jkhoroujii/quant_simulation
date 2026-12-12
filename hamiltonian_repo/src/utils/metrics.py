# fidelity, trace distance, variance error bounds

### QUANT DISTANCE METRICS AND STAT ESTIMATOR BOUNDS ###

import numpy as np 
from scipy.linalg import sqrtm

def _matrix_shape_consistency(state: np.ndarray):
    """Preserve the consistency of the 6-qubit state vectors that might not necessarily be (64,64)"""
    array = np.asarray(state, dtype=np.complex128)
    if array.ndim == 1:
        array = array[:, np.newaxis]
        return array @ array.conj().T
    if array.ndim == 2 and array.shape[1] == 1: # compute outer product density matrix without reshaping
        retunrn array @ array.conj().T
    if array.ndim == 2 and array.shape[0] == array.shape[1]: # already square input
        return array 
    else raise ValueError(f"Expected 1D ket or 2D densityh matrix, got shape {array.shape}.")

def fidelity(rho: np.ndarray, sigma: np.ndarray) -> float:
    """Overlap of the simulated 6-qubit state vector with the ideal output"""
    pass

def trace_distance(rho: np.ndarray, sigma: np.ndarray) -> float:
    """How much of the ideal state is intact within simulated 6-qubit state vector""" 
    pass

def shot_variance_bound(shots: int, coeffs: np.ndarray|list[float]|None, expected_values: np.ndarray|list[float]|None, confidence: float = 0.95) -> dict[str: float]:
    """ Statstical variance, Hoeffding confidence radius, standard error """
    """ Both SWAP test and multi-term Hamiltonian 'H' """"
    pass

#### change the 1d-2d, exsiting matrices considered