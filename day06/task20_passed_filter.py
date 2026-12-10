import numpy as np

scores = np.array([45, 60, 72, 88, 51, 95])

print("Сравнение:", scores >= 60)
print("Зачётные баллы:", scores[scores >= 60])
