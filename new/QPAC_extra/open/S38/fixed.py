from qiskit import QuantumCircuit
qc = QuantumCircuit(2)
qc.x(0)
qc.x(1)
answer = qc.depth()
