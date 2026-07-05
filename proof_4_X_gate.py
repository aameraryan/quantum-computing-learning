"""
Proof #4

Statement
---------
Applying X gate to a newly created qubit results in reversing the measurememt probabilities (ie. converts 0 -> 1).
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(1, 1)
qc.x(0)
qc.measure(0, 0)

simulator = AerSimulator()
job = simulator.run(qc, shots=1000)
result = job.result()
counts = result.get_counts()

print("Result :: counts: ", counts)

# Sample outputs
# Result :: count:  {'1': 1000}