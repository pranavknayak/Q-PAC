from qiskit import QuantumCircuit
circuits = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(8)]
selected = circuits[-6].name
