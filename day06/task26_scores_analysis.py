import numpy as np

scores = np.array([78, 55, 91, 64, 42, 88, 70, 95])

print("Количество:", scores.size)
print("Среднее:", np.mean(scores))
print("Минимум:", np.min(scores))
print("Максимум:", np.max(scores))
print("60 и выше:", scores[scores >= 60])
print("Ниже 60:", scores[scores < 60])
