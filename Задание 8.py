import random

n = random.randint(1, 10000)
print(f"{'='*50}")
print(f"Сгенерировано n = {n}")
print(f"{'='*50}")

array = [random.randint(1, 1000) for _ in range(n)]
print(f"Создан массив из {n} элементов")
print(f"Первые 10 элементов: {array[:10]}")
print(f"Последние 10 элементов: {array[-10:] if n > 10 else array}")

power = 1
while power < n:
    power *= 2
print(f"\nБлижайшая степень двойки сверху к {n}: {power}")

zeros_to_add = power - n
if zeros_to_add > 0:
    array.extend([0] * zeros_to_add)
    print(f"Добавлено {zeros_to_add} нулей")
else:
    print("Нули добавлять не нужно (размер уже является степенью двойки)")

print(f"\n{'='*50}")
print(f"РЕЗУЛЬТАТ:")
print(f"Исходный размер: {n}")
print(f"Конечный размер: {len(array)}")
print(f"Должно быть: {power}")
print(f"Дополнено нулями: {zeros_to_add}")
print(f"\nПервые 10 элементов результата: {array[:10]}")
print(f"Последние 10 элементов результата: {array[-10:]}")