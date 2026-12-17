from qiskit.circuit.random import random_circuit
qc = random_circuit(3, 3)
qc.metadata = {'test_header': 'test'}
test_job = execute(qc, backend=backend)
