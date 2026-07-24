"""
Proof #7

Statement
---------
Applying Ry with different rotation angles changes the measurement probabilities smoothly rather than jumping between fixed values.
"""

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from math import pi

ANGLES = [
    0,
    pi/4,
    pi/2,
    3*(pi/4),
    pi
]

simulator = AerSimulator()

for radian in ANGLES:
    qc = QuantumCircuit(1, 1)
    qc.ry(radian, 0)
    qc.measure(0, 0)
    job = simulator.run(qc, shots=1000)
    result = job.result()
    counts = result.get_counts()
    print(f"Result for radian {radian} : {counts}")


# Sample Output
# Result for radian 0 : {'0': 1024}
# Result for radian 0.7853981633974483 : {'1': 157, '0': 867}
# Result for radian 1.5707963267948966 : {'0': 496, '1': 528}
# Result for radian 2.356194490192345 : {'1': 888, '0': 136}
# Result for radian 3.141592653589793 : {'1': 1024}