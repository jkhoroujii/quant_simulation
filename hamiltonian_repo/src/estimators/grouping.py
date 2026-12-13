# Pauli term grouping 
    """
    For 2 Pauli terms to commute, each qubit compared must either be the same or one must be I
    """

from typing import List, Tuple

def is_qubitwise_commuting(pauli_a: str, pauli_b: str) -> bool:
    pass

def group_pauli_str(terms: List[Tuple[str, float]]) -> List[List[Tuple[str, float]]]:
    pass