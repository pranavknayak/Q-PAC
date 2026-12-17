from qiskit import QuantumCircuit
qc = QuantumCircuit(1)
qc.x(0)
answer = qc.repeat(2)
