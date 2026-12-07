"""
    Project: Hamiltonian Simulation and Estimator Benchmarking
    Description: Package that simulates 6-10 qubit sppin/lattice dynamics across both gate-based and analog inspired Hamiltonian schedules
    Deliverable: Installable repo using pytest suite, CLI benchmark runner, Docker + technical benchmark note with MSE pareto curves
"""

"""
    Structure:
        Simulator: approximates the time evolution operator e^(iHt) of a hamiltonian H over time t 
        Estimator: takes a (parameterised) quant circuit, parameter values, and a Hamiltonian observable and returns the expected value 
        ---
        Simulator (models): Trotter-Suzuki, exact
        Estimator (base): exact statevector, Pauli grouping
        Hamiltonians: benchmark problem generators (Ising, Heisenberg, H.O)
        Core: timing, memory tracking, error metrics and fidelity
        cli.py: command line interface on user devices 
"""