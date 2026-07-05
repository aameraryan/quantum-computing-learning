"""
Proof #1

Statement
---------
Every newly created qubit starts in the |0⟩ state.

Hypothesis
----------
If we create a new qubit and immediately measure it,
every execution should return 0.

Experiment
----------
1. Create a new qubit.
2. Measure it immediately.
3. Repeat the experiment many times.

Expected Result
---------------
Every measurement returns 0.

Conclusion
----------
The experiment confirms the hypothesis.

Every newly created qubit was measured as |0⟩ across
1000 independent executions.

Therefore, newly initialized qubits start in the |0⟩ state.

New Questions
-------------
1. Can we intentionally move the qubit away from |0⟩?
2. What happens if we apply a gate before measuring?
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(1, 1) # 1 qubit, 1 bit
qc.measure(0, 0)

simulator = AerSimulator()
job = simulator.run(qc, shots=1000) # shots= repitations (to calculate the avg/probability)
result = job.result()

counts = result.get_counts()

print("Result :: counts: ", counts)

# Sample output
# Result :: counts:  {'0': 1000}


