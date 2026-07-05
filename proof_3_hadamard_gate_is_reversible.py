"""
Proof #3

Statement
Hadamard gate is reversible. That means applying it on a new qubit twice or any even number of times, and measure it then it will always return 0
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(1, 1)
qc.h(0)
qc.h(0)
qc.h(0)
qc.h(0)
qc.measure(0, 0)

simulator = AerSimulator()
job = simulator.run(qc, shots=1000)
result = job.result()
counts = result.get_counts()

print("Result :: counts: ", counts)

# Sample outputs
# Result :: counts:  {'0': 1000}
# Result :: counts:  {'0': 1000}
# Result :: counts:  {'0': 1000}
# Result :: counts:  {'0': 1000}
# Result :: counts:  {'0': 1000}
