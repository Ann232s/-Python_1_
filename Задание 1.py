try:
    text = input("Введите число: ")

    text = text.replace(",", ".")

    number = float(text)

    if number < 0:
        print("Некорректный формат!")
    else:
        rubles = int(number)
        kopecks = int((number - rubles) * 100 + 0.5)
        print(f"{rubles} руб. {kopecks:02d} коп.")

except:
    print("Некорректный формат!")