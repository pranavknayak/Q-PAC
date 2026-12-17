from qiskit import QuantumCircuit
from math import pi
qc = QuantumCircuit(3, 3)
qc.x(0)
qc.x(1)
qc.cx(0,2)
qc.cx(0,1)
