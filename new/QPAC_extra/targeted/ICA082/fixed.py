from qiskit import QuantumCircuit
circuits = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(8)]
for circuit in circuits:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(8):
    selected.append(circuits[(i + 1) % len(circuits)].name)
