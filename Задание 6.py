text = input("Введите текст: ")
char_count = {}

for char in text:
    if char in char_count:
        char_count[char] = char_count[char] + 1
    else:
        char_count[char] = 1

print("Символы, которые встречаются ровно 1 раз:")
for char in char_count:
    if char_count[char] == 1:
        print(char, end=" ")