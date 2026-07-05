from qiskit import QuantumCircuit
from qiskit.visualization import plot_bloch_multivector
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(1)
state = Statevector.from_instruction(qc)
print("Initial state : ", state)
qc.h(0)
state = Statevector.from_instruction(qc)
print("State after H gate : ", state)
qc.z(0)
state = Statevector.from_instruction(qc)
print("State after Z gate : ", state)
qc.x(0)
state = Statevector.from_instruction(qc)
print("State after X gate : ", state)
