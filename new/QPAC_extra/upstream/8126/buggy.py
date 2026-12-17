from qiskit.circuit import Parameter
time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)
U1 = Suzuki(1, order=1).convert(time * H)
t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)
U2_t = U2.bind_parameters({t: time})
