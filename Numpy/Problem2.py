from itertools import count
import numpy as np
temperatures = np.array([22, 35, 18, 41, 29, 15, 38, 25, 44, 12])
print(temperatures[temperatures>30])
print(temperatures[temperatures<20])
print(temperatures[(temperatures>=20) & (temperatures<=35)])
print(np.sum(temperatures>30))