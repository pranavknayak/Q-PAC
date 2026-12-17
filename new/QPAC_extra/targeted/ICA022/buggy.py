from qiskit import QuantumCircuit
batch = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(5)]
selected = batch[-4].name
