from qiskit import QuantumCircuit
from math import pi
qc = QuantumCircuit(3, 3)
qc.x(0)
qc.x(1)
qc.ccx(0,2,1)
