from qiskit import QuantumCircuit
bank = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(8)]
selected = bank[-5].name
