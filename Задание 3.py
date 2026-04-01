card_number = input("Введите номер карты (16 цифр): ")
card_number = card_number.replace(" ", "")

if len(card_number) == 16 and card_number.isdigit():
    first_part = card_number[:4]
    last_part = card_number[-4:]
    hidden_card = f"{first_part} **** **** {last_part}"
    print(hidden_card)
else:
    print("Ошибка! Номер карты должен содержать 16 цифр.")