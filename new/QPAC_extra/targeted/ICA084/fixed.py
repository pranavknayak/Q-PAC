from qiskit import QuantumCircuit
batch = []
batch.append(QuantumCircuit(1, name="q0"))
batch.append(QuantumCircuit(2, name="q1"))
batch.append(QuantumCircuit(3, name="q2"))
batch.append(QuantumCircuit(4, name="q3"))
for circuit in batch:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(4):
    selected.append(batch[(i + 1) % len(batch)].name)
