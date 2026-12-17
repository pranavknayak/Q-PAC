from qiskit import QuantumCircuit
experiments = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(5)]
for circuit in experiments:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(5):
    selected.append(experiments[(i + 1) % len(experiments)].name)
