from qiskit import QuantumCircuit
bank = [QuantumCircuit(1, name="q0"), QuantumCircuit(2, name="q1"), QuantumCircuit(3, name="q2")]
for circuit in bank:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(3):
    selected.append(bank[(i + 1) % len(bank)].name)
