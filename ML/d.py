# Linear Algebra

import numpy as np

A = np.array([
    [2, 1],
    [1, 2]
])
values, vectors = np.linalg.eig(A)

print(values)
print(vectors)