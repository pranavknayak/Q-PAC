from qiskit.circuit.library import Diagonal
qc = QuantumCircuit(3)
qc.append(Diagonal([1, 1, -1, 1, 1, 1, 1, 1]), [0, 1, 2])
backend = Aer.get_backend('unitary_simulator')
tqc = transpile(qc, backend)
job = backend.run(tqc)
