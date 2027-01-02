# Ising, Heisenberg, Hubbard

from __future__ import annotations 
from hamiltonians.base import HamiltonianBase, PauliTerm

def _make_label(n_qubits: int, ops: dict[int, str]) -> str: 
    # build an n-qubit pauli string from {qubit_index: pauli_char}
    pass

def _bond_pairs(n_sites: int, periodic: bool) -> list[tuple(int, int)]: 
    # return nearest neighbour (i, j) pairs for a 1D chain
    pass

class TraverseFieldIsing(HamiltonianBase):
    pass

class HeisenbergXXX(HamiltonianBase): 
    pass

class HubbardModel(HamiltonianBase): 
    pass