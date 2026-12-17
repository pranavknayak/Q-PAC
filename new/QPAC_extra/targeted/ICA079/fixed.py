from qiskit import QuantumCircuit
batch = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(5)]
for circuit in batch:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(5):
    selected.append(batch[(i + 1) % len(batch)].name)
