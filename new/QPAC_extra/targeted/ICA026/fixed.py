from qiskit import QuantumCircuit
bank = [QuantumCircuit(1, name="q0"), QuantumCircuit(2, name="q1"), QuantumCircuit(3, name="q2")]
selected = bank[-1].name
