from qiskit import QuantumCircuit
circuits = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(8)]
for circuit in circuits:
    circuit.h(0)
    circuit.measure_all()
selected = circuits[6].name
