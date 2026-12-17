from qiskit import QuantumCircuit
batch = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(8)]
for circuit in batch:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(8):
    selected.append(batch[len(batch) - 1 - i].name)
