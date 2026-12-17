from qiskit import QuantumCircuit
qc = QuantumCircuit(1)
qc.s(0)
answer = qc.inverse()
