from qiskit import QuantumCircuit
jobs = [QuantumCircuit(1, name="q0"), QuantumCircuit(2, name="q1"), QuantumCircuit(3, name="q2")]
selected = jobs[-2].name
