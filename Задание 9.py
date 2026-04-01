banknotes = {
    5000: 10,
    2000: 10,
    1000: 10,
    500: 10,
    200: 10,
    100: 10,
    50: 10,
    10: 10
}

try:
    amount = int(input("Введите сумму для снятия: "))
except:
    print("Ошибка: введите целое число!")
    exit()
if amount <= 0:
    print("Сумма должна быть положительной!")
    exit()

available = banknotes.copy()
result = {}
remaining = amount

for nominal in sorted(available.keys(), reverse=True):
    if remaining == 0:
        break

    max_can_give = min(available[nominal], remaining // nominal)

    if max_can_give > 0:
        result[nominal] = max_can_give
        remaining -= max_can_give * nominal
if remaining == 0:
    output_parts = []
    for nominal in sorted(result.keys(), reverse=True):
        output_parts.append(f"{result[nominal]}*{nominal}")
    print(" + ".join(output_parts))
else:
    print("Операция не может быть выполнена!")