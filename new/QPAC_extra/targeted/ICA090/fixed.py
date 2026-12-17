from qiskit import QuantumCircuit
jobs = []
jobs.append(QuantumCircuit(1, name="q0"))
jobs.append(QuantumCircuit(2, name="q1"))
jobs.append(QuantumCircuit(3, name="q2"))
jobs.append(QuantumCircuit(4, name="q3"))
for circuit in jobs:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(4):
    selected.append(jobs[(i + 1) % len(jobs)].name)
