import numpy as np

sales = np.array([[200, 150, 300],
                  [180, 220, 170],
                  [310, 130, 250]])
target=np.array([200, 180, 250])
boosted=sales * 1.1
print(boosted)
difference=sales - target
print(difference)
print(difference[difference<0])
print(np.sum(difference<0))
print(np.sum(sales, axis=1))