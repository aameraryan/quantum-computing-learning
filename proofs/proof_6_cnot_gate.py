"""
Proof #6

Statement
---------
Applying a Hadamard gate to the control qubit and then a CNOT gate creates a Bell state.
CNOT : flip second qubit ONLY if 1st qubit is 1

00 -> 00
01 -> 01
10 -> 11
11 -> 10
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

from qiskit.quantum_info import Statevector

qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure(0, 0)
qc.measure(1, 1)

simulator = AerSimulator()
job = simulator.run(qc)
result = job.result()
counts = result.get_counts()

print("Result :: counts: ", counts)

# Sample outputs
# Result :: counts:  {'11': 509, '00': 515}