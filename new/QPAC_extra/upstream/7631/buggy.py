from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
sim = AerSimulator(method='statevector')
circ = QuantumCircuit(3)
circ.initialize('+++')
circ.save_statevector()
sv = sim.run(circ).result().get_statevector(circ)
