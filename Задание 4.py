text = input("Привет, напиши что-то):")

words = text.split()
long_words = []
medium_words = []
short_words = []

for word in words:
    length = len(word)

    if length > 7:
        long_words.append(word)
    elif length >= 4:
        medium_words.append(word)
    else:
        short_words.append(word)
print("Слова длиной больше 7 символов:")
print(long_words)

print("Слова длиной 4 до 7 символов:")
print(medium_words)

print("Слова длиной меньше 4 символов:")
print(short_words)