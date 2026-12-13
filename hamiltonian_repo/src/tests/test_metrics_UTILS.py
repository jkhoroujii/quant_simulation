### TESTS SOURCED FROM GEMINI ###

import numpy as np
from utils import (
    fidelity,
    pauli_string_to_matrix,
    shot_variance_bound,
    trace_distance,
)

# 1. Build a 6-qubit Transverse-Field Ising Hamiltonian term: -0.5 * ZZIIII + 0.8 * XIIIII
H_6q = -0.5 * pauli_string_to_matrix("ZZIIII") + 0.8 * pauli_string_to_matrix("XIIIII")
assert H_6q.shape == (64, 64), "Must be 64x64 for 6 qubits!"

# 2. Compare ground state |000000> against a noisy version
ket_000000 = np.zeros(64, dtype=np.complex128)
ket_000000[0] = 1.0
rho_pure = np.outer(ket_000000, ket_000000.conj())
rho_noisy = 0.9 * rho_pure + 0.1 * (np.eye(64) / 64)

print(f"6-Qubit Fidelity:       {fidelity(rho_pure, rho_noisy):.4f}")
print(f"6-Qubit Trace Distance: {trace_distance(rho_pure, rho_noisy):.4f}")
print(f"Estimator Bounds:       {shot_variance_bound(shots=2000, coeffs=[-0.5, 0.8])}")