from qiskit.circuit import Parameter
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.synthesis import SuzukiTrotter
suzuki = SuzukiTrotter(order=2, reps=1)
time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)
U1 = PauliEvolutionGate(H, time=time, synthesis=suzuki).definition
t = Parameter('t')
U2 = PauliEvolutionGate(H, time=t, synthesis=suzuki).definition
U2_t = U2.bind_parameters({t: time})
