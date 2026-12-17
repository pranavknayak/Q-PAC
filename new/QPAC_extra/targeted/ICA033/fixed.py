from qiskit import QuantumCircuit
jobs = []
jobs.append(QuantumCircuit(1, name="q0"))
jobs.append(QuantumCircuit(2, name="q1"))
jobs.append(QuantumCircuit(3, name="q2"))
jobs.append(QuantumCircuit(4, name="q3"))
selected = jobs[-2].name
