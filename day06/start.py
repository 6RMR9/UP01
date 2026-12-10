import numpy as np

numbers = np.array([10, 20, 30, 40, 50])
print(numbers)
print("size:", numbers.size)
print("ndim:", numbers.ndim)
print("shape:", numbers.shape)
print("dtype:", numbers.dtype)

print("Первый:", numbers[0])
print("Последний:", numbers[-1])
print("Срез:", numbers[1:4])
print("Плюс 5:", numbers + 5)
print("Сумма:", np.sum(numbers))
print("Среднее:", np.mean(numbers))
print("Минимум:", np.min(numbers))
print("Максимум:", np.max(numbers))
