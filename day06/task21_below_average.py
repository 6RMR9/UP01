import numpy as np

data = np.array([12, 7, 25, 18, 3, 20])
average = np.mean(data)

print("Среднее:", average)
print("Ниже среднего:", data[data < average])
