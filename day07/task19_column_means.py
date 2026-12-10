import numpy as np

table = np.array([
    [10, 20, 30],
    [40, 50, 60],
])

print("Среднее по столбцам:", np.mean(table, axis=0))
print("Среднее по строкам:", np.mean(table, axis=1))
