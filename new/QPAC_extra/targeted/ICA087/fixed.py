from qiskit import QuantumCircuit
circuits = []
circuits.append(QuantumCircuit(1, name="q0"))
circuits.append(QuantumCircuit(2, name="q1"))
circuits.append(QuantumCircuit(3, name="q2"))
circuits.append(QuantumCircuit(4, name="q3"))
circuits.append(QuantumCircuit(5, name="q4"))
circuits.append(QuantumCircuit(6, name="q5"))
circuits.append(QuantumCircuit(7, name="q6"))
for circuit in circuits:
    circuit.h(0)
    circuit.measure_all()
selected = []
for i in range(7):
    selected.append(circuits[(i + 1) % len(circuits)].name)
