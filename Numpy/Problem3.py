import numpy as np
marks = np.array([[78, 55, 90],
                  [44, 88, 63],
                  [91, 72, 50]])
print(np.sum(marks))
print(np.mean(marks, axis=1))
print(np.max(marks, axis=0))
print(np.argmax(marks))
idx=np.argmax(marks)
print(marks.flatten()[idx]) #flatten turned 2d array into 1d array