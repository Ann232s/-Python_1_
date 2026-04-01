password = input("Введите пароль: ")

score = 0

if len(password) >= 12:
    score += 3
elif len(password) >= 8:
    score += 2
elif len(password) >= 6:
    score += 1

has_lower = False
has_upper = False
has_digit = False
has_special = False

special = "!@#$%^&*"

for char in password:
    if char.islower():
        has_lower = True
    elif char.isupper():
        has_upper = True
    elif char.isdigit():
        has_digit = True
    elif char in special:
        has_special = True

if has_lower:
    score += 1
if has_upper:
    score += 1
if has_digit:
    score += 1
if has_special:
    score += 2

bad_passwords = ["123456", "password", "qwerty", "admin", "111111"]

if password.lower() in bad_passwords:
    score = 0

print("\n" + "="*40)
print(f"Баллы: {score} из 8")

if score >= 7:
    print("Надежность: ВЫСОКАЯ")
    print("Пароль отличный!")
elif score >= 5:
    print("Надежность: СРЕДНЯЯ")
    print("Пароль неплохой, но можно улучшить")
elif score >= 3:
    print("Надежность: НИЗКАЯ")
    print("Пароль слабый, лучше изменить")
else:
    print("Надежность: ОЧЕНЬ НИЗКАЯ")
    print("Пароль слишком простой! Срочно измените!")

print("\nСоветы:")
if len(password) < 8:
    print("- Сделайте пароль длиннее (минимум 8 символов)")
if not has_upper:
    print("- Добавьте заглавные буквы")
if not has_lower:
    print("- Добавьте строчные буквы")
if not has_digit:
    print("- Добавьте цифры")
if not has_special:
    print("- Добавьте спецсимволы (!@#$%^&*)")