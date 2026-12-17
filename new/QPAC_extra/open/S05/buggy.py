from qiskit import QuantumCircuit
from math import pi
qc = QuantumCircuit(3, 3)
qc.x(0)
qc.swap(0,1)
