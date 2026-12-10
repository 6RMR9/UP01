import numpy as np

scores = np.array([78, 55, 91, 64, 42, 88, 70, 95, 60, 83])

print("Исходный массив:", scores)
print("Количество:", scores.size)
print("Тип элементов:", scores.dtype)
print("Средний балл:", np.mean(scores))
print("Минимальный балл:", np.min(scores))
print("Максимальный балл:", np.max(scores))
print("Сумма баллов:", np.sum(scores))
print("60 и выше:", scores[scores >= 60])
print("Ниже 60:", scores[scores < 60])
print("Первые три:", scores[:3])
print("Последние три:", scores[-3:])

scores[3] = 80
print("После замены:", scores)

new_scores = scores + 5
print("После увеличения на 5:", new_scores)
print("Новый средний балл:", np.mean(new_scores))
