from qiskit import QuantumCircuit
batch = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(8)]
selected = batch[-2].name
