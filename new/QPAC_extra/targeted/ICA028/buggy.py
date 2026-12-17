from qiskit import QuantumCircuit
jobs = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(5)]
selected = jobs[-5].name
