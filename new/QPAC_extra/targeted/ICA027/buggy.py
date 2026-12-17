from qiskit import QuantumCircuit
batch = []
batch.append(QuantumCircuit(1, name="q0"))
batch.append(QuantumCircuit(2, name="q1"))
batch.append(QuantumCircuit(3, name="q2"))
batch.append(QuantumCircuit(4, name="q3"))
selected = batch[-1].name
