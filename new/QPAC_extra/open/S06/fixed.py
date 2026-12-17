from qiskit import QuantumCircuit
from math import pi
qc = QuantumCircuit(3, 3)
qc.h(0)
qc.s(0)
qc.sdg(0)
