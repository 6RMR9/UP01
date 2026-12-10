import numpy as np

results = np.array([
    [70, 80, 90, 60, 75],
    [55, 65, 85, 95, 70],
])

print("Среднее по группам:", np.mean(results, axis=1))
print("Среднее по заданиям:", np.mean(results, axis=0))
print("Минимум:", np.min(results))
print("Максимум:", np.max(results))
