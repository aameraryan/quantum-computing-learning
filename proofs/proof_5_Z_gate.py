"""
Proof #5

Statement
---------
Applying Z gate to a newly created qubit results in same measurememt probabilities (ie. 0 remains 0).
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(1, 1)
qc.z(0)
qc.measure(0, 0)

simulator = AerSimulator()
job = simulator.run(qc, shots=1000)
result = job.result()
counts = result.get_counts()

print("Result :: counts: ", counts)

# Sample outputs
# Result :: count:  {'0': 1000}