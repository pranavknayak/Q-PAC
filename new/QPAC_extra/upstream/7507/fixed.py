from qiskit.circuit import QuantumCircuit, Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import SuzukiTrotter, MatrixExponential
from qiskit.quantum_info import Operator, SparsePauliOp
time = Parameter('t')
op = SparsePauliOp.from_list([('IXY', 1), ('IYX', 1), ('ZZI', -1)])
synth = MatrixExponential()
evo = PauliEvolutionGate(op, time=time, synthesis=synth)
circuit = QuantumCircuit(op.num_qubits)
circuit.append(evo, range(op.num_qubits))
value = 0.23
bound = circuit.assign_parameters([value])
