from qiskit import QuantumCircuit
circuits = [QuantumCircuit(1, name="q0"), QuantumCircuit(2, name="q1"), QuantumCircuit(3, name="q2")]
selected = circuits[-1].name
