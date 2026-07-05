"""
Proof #2

Statement
---------
Applying a Hadamard gate (superposition) to a newly created qubit results in
approximately equal probabilities of measuring 0 and 1.
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(1, 1)
qc.h(0)
qc.measure(0, 0)

simulator = AerSimulator()
job = simulator.run(qc, shots=1000)
result = job.result()
counts = result.get_counts()

print("Result :: counts: ", counts)

# Sample outputs
# Result :: count:  {'1': 506, '0': 494}
# Result :: count:  {'0': 497, '1': 503}
# Result :: count:  {'0': 498, '1': 502}
# Result :: count:  {'1': 467, '0': 533}
# Result :: count:  {'1': 496, '0': 504}