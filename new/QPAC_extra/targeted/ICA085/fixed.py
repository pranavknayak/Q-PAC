from qiskit import QuantumCircuit
jobs = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(5)]
for circuit in jobs:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(5):
    selected.append(jobs[(i + 1) % len(jobs)].name)
