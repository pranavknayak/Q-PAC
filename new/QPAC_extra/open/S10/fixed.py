from qiskit import QuantumCircuit
from math import pi
qc = QuantumCircuit(3, 3)
qc.h(0)
qc.cx(0,1)
qc.cx(1,2)
