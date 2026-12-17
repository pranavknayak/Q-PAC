from qiskit import QuantumCircuit
qc = QuantumCircuit(1)
part = QuantumCircuit(1)
part.x(0)
qc.compose(part, inplace=False)
