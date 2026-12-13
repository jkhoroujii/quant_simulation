# Pauli term grouping 
    """
    For 2 Pauli terms to commute, each qubit compared must either be the same or one must be I
    """

from typing import List, Tuple

def is_qubitwise_commuting(pauli_a: str, pauli_b: str) -> bool:
    """ Return True if each pair of qubits commutes """
    if len(pauli_a) != len(pauli_b): 
        raise ValueError("Pauli strings must be of the same length to be grouped.")
    for a, b in zip(pauli_a, pauli_b):
        if a != "I" and b != "I", and a != b:
            return False
    return True

def group_pauli_str(terms: List[Tuple[str, float]]) -> List[List[Tuple[str, float]]]:
    """ List of (pauli_str, coeff) pairs into QubitWise Commuting measurements """
    groups = []
    for term in hamiltonian_terms:
        pauli_str, _ = term
        placed_into = False
        for group in groups:
            if all(
                is_qubitwise_commuting(pauli_str, existing[0] for existing in group)
            ):
            group.append(term)
            placed_into = True 
            break
        if not placed_into:
            groups.append([term])
    return groups