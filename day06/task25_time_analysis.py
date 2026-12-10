import numpy as np

times = np.array([25, 30, 18, 40, 22, 35])
average = np.mean(times)

print("Все значения:", times)
print("Среднее время:", average)
print("Минимум:", np.min(times))
print("Максимум:", np.max(times))
print("Больше среднего:", times[times > average])
