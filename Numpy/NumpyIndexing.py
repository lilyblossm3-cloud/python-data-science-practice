import numpy as np
scores = np.array([88, 45, 92, 76, 55, 100, 63, 81])
print(scores[0])
print(scores[-1])
print(scores[2:5])
print(scores[ : : 2])
print(scores[-3:])
print(scores[3:])
grid = np.array([[10, 20, 30],
                 [40, 50, 60],
                 [70, 80, 90]])
print(grid[1, 2])
print(grid[1, :])
print(grid[:, 2])