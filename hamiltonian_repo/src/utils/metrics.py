# fidelity, trace distance, variance error bounds

### QUANT DISTANCE METRICS AND STAT ESTIMATOR BOUNDS ###

import numpy as np 
from scipy.linalg import sqrtm

def _matrix_shape_consistency(state: np.ndarray):
    """Preserve the consistency of the 6-qubit state vectors that might not necessarily be (64,64)"""
    array = np.asarray(state, dtype=np.complex128) 
    if array.ndim == 1: # make a 1D into 2D 
        array = array[:, np.newaxis]
        return array @ array.conj().T
    if array.ndim == 2 and array.shape[1] == 1: # compute outer product density matrix without reshaping
        return array @ array.conj().T
    if array.ndim == 2 and array.shape[0] == array.shape[1]: # already square input
        return array 
    else: 
        raise ValueError(f"Expected 1D ket or 2D densityh matrix, got shape {array.shape}.")

def fidelity(rho: np.ndarray, sigma: np.ndarray) -> float:
    """Overlap of the simulated 6-qubit state vector with the ideal output"""
    """ Use Uhlmann-Jozsa """
    rho_dm = _matrix_shape_consistency(rho) # ensure consistency in type in sigma vs rho
    sigma_dm = _matrix_shape_consistency(sigma)
    if rho_dm.shape != sigma_dm.shape:
        raise ValueError(f"Dimension mismatch: {rho_dm.shape} vs {sigma_dm.shape}")
    sqrt_rho = sqrtm(rho_dm) # calculate full fidelity Uhlmann-Josza 
    inner = sqrt_rho @ sigma_dm @ sqrt_rho
    final_value = np.real(np.trace(sqrtm(inner))) ** 2 # adds entries along the main diagonal of the matrix via trace 
    return float(np.clip(final_value, 0.0, 1.0)) # force into eigenvalue interval and convert to float 

def trace_distance(rho: np.ndarray, sigma: np.ndarray) -> float:
    """How much of the ideal state is intact within simulated 6-qubit state vector""" 
    rho_dm = _matrix_shape_consistency(rho) # ensure consistency in type in sigma vs rho
    sigma_dm = _matrix_shape_consistency(sigma)
    if rho_dm.shape != sigma_dm.shape:
        raise ValueError(f"Dimension mismatch: {rho_dm.shape} vs {sigma_dm.shape}")
    # compute individual values within the formula and reconstruct to get the answer
    singular_values = np.linalg.svd(rho_dm-sigma_dm, compute_uv=False)
    final_value = 0.5 * np.sum(singular_values)
    return float(np.clip(final_value, 0.0, 1.0))

def shot_variance_bound(shots: int, coeffs: np.ndarray|list[float]|None = None, expected_values: np.ndarray|list[float]|None = None, confidence: float = 0.95) -> dict[str: float]:
    """ Statstical variance, Hoeffding confidence radius, standard error """
    """ Both SWAP test and multi-term Hamiltonian 'H' """
    if shots <= 0: raise ValueError("Number of shots must be a positive integer to calculate.")
    delta = 1.0 - confidence # failure probability 
    if coeffs is None: # single Pauli observable within [-1,1]
        if expected_values is not None:
            exp_val = float(np.asarray(expected_values).item())
            variance = max(0.0, 1.0 - exp_val ** 2)
        else:  # worst case variance occurs at <P> = 0 so variance = 1/N
            variance = 1 / shots
        bound_range = 2.0 # [-1, 1] width 
    else:
        coeffs_here = np.asarray(coeffs, dtype=float)
        if expected_values is not None: 
            exps = np.asarray(expected_values, dtype=float)
            # assuming exact Pauli measurements 
            variance = float(np.sum((coeffs_here**2) * (1.0 - exps**2))) / shots
        else: # worst case variance bound sum(c_k^2)/N
            variance = float(np.sum(coeffs_here**2)) / shots 
        # Hoeffding interval width scales with 2 * sum(|c_k|)
        bound_range = 2.0 * float(np.sum(np.abs(coeffs_here)))
    std_error = float(np.sqrt(variance))
    # hoeffding bound
    hoeffding_epsilon = float(bound_range * np.sqrt(np.log(2.0 / delta) / (2.0 * shots)))
    return {
        "variance": variance, 
        "std_error": std_error,
        "hoeffding_epsilon": hoeffding_epsilon
    }