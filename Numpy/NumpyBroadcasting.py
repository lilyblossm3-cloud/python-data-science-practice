import numpy as np


temps_celsius = np.array([0, 20, 37, 100])
matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])
grid=np.array([10, 20, 30])
row=np.array([10, 20])

F = temps_celsius * (9/5) + 32
d=matrix + grid
c=matrix + row

print(F)
print(matrix * 2)
print(d)
print(d.shape)
print(c)

