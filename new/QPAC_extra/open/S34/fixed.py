from qiskit import QuantumCircuit
ref = QuantumCircuit(1)
trial = ref.copy()
trial.h(0)
