text = input("Введите текст: ")
text = text.replace(",", " , ")

words = text.split()

for i in range(len(words)):
    if words[i][0].isupper():
        words[i] = words[i].upper()
result = " ".join(words)
result = result.replace(" , ", ", ")
print(result)