from qiskit import QuantumCircuit
experiments = []
experiments.append(QuantumCircuit(1, name="q0"))
experiments.append(QuantumCircuit(2, name="q1"))
experiments.append(QuantumCircuit(3, name="q2"))
experiments.append(QuantumCircuit(4, name="q3"))
experiments.append(QuantumCircuit(5, name="q4"))
experiments.append(QuantumCircuit(6, name="q5"))
experiments.append(QuantumCircuit(7, name="q6"))
for circuit in experiments:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(7):
    selected.append(experiments[(i + 1) % len(experiments)].name)
