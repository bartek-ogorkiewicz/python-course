import numpy as np

wA = np.linspace(0, 1, 11)
wB = np.linspace(2, 3, 11)

xA = np.array([1.0, 2.2, 2.0, 1.5, 3.2])
xB = np.array([1.3, 1.1, 2.4, 3.2, 1.2])
y = np.array([0, 1, 1, 0, 1])

z = wA.reshape(11, 1, 1) * xA + wB.reshape(1, 11, 1) * xB

M = 1 / (1 + np.exp(-z))

mse = ((y - M) ** 2).mean(axis=2)

print(mse)
