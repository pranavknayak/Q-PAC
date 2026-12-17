from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
t = Parameter('t')
qc = QuantumCircuit(1)
qc.rx(t,0)
qc = qc.assign_parameters({t: 1})
