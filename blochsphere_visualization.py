from qiskit import QuantumCircuit
from qiskit.visualization import plot_bloch_multivector
from qiskit.quantum_info import Statevector
from matplotlib import pyplot as plt

qc = QuantumCircuit(1)

state = Statevector.from_instruction(qc)
print(state)
plot_bloch_multivector(state)
plt.show()