from qiskit import QuantumCircuit
batch = [QuantumCircuit(1) for _ in range(2)]
batch[0].x(0)
