from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import SuzukiTrotter, MatrixExponential
from qiskit.quantum_info import Operator
time = Parameter('t')
op = (I ^ X ^ Y) + (I ^ Y ^ X) - (Z ^ Z ^ I)
synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=time, synthesis=synth)
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
value = 0.23
bound = circuit.bind_parameters([value])
