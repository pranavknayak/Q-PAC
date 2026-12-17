from qiskit import QuantumCircuit
batch = [QuantumCircuit(1)] * 2
batch[0].x(0)
