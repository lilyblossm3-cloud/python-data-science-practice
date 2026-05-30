import numpy as np

student_scores = np.array([[55, 70, 90],
                            [40, 85, 60],
                            [95, 50, 75]])
curved= student_scores + 5
grid=np.array([10, 5, 20])
subject_bonus= student_scores + grid
print(student_scores[0, 2])
print(student_scores[2, :])
print(student_scores[ : ,1])
print(curved)
print(subject_bonus)
print(subject_bonus.shape)