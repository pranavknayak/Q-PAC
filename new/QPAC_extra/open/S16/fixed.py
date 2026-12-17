from qiskit import QuantumCircuit
from math import pi
qc = QuantumCircuit(3, 3)
qc.h(0)
qc.h(1)
qc.cz(0,1)
