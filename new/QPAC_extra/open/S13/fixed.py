from qiskit import QuantumCircuit
from math import pi
qc = QuantumCircuit(3, 3)
qc.x(1)
qc.measure(1,0)
