import qiskit_aer
from qiskit.circuit.library import Diagonal
qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])
backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
