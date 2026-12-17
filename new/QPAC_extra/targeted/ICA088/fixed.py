from qiskit import QuantumCircuit
bank = [QuantumCircuit(t + 1, name=f"q{t}") for t in range(8)]
for circuit in bank:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(8):
    selected.append(bank[(i + 1) % len(bank)].name)
