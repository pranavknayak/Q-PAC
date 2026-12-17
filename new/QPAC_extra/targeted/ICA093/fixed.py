from qiskit import QuantumCircuit
bank = []
bank.append(QuantumCircuit(1, name="q0"))
bank.append(QuantumCircuit(2, name="q1"))
bank.append(QuantumCircuit(3, name="q2"))
bank.append(QuantumCircuit(4, name="q3"))
bank.append(QuantumCircuit(5, name="q4"))
bank.append(QuantumCircuit(6, name="q5"))
bank.append(QuantumCircuit(7, name="q6"))
for circuit in bank:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(7):
    selected.append(bank[(i + 1) % len(bank)].name)
