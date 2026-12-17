from qiskit import QuantumCircuit
experiments = [QuantumCircuit(1, name="q0"), QuantumCircuit(2, name="q1"), QuantumCircuit(3, name="q2"), QuantumCircuit(4, name="q3"), QuantumCircuit(5, name="q4"), QuantumCircuit(6, name="q5")]
for circuit in experiments:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(6):
    selected.append(experiments[(i + 1) % len(experiments)].name)
