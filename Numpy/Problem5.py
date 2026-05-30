import numpy as np

students = np.array([[45, 78, 62, 90],
                     [88, 55, 74, 60],
                     [72, 91, 48, 85],
                     [33, 67, 80, 70]])
target=[0,0,5,0]
print(np.mean(students, axis=1))
print(np.max(students, axis=0))
print(students[students>75])
corrected=students + target
print(corrected)
average=np.mean(corrected, axis=1)
print(students[average>70])
highest=np.argmax(np.sum(students, axis=1))
print("Student", highest)