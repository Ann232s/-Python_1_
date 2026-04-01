print("Введите адреса (каждый с новой строки, пустая строка для завершения):")
addresses = []
while True:
    addr = input()
    if addr == "":
        break
    addresses.append(addr)

new_addresses = [
    (("http://" + a if a.startswith("www") else a) + ".com"
     if not (("http://" + a if a.startswith("www") else a)).endswith(".com")
     else ("http://" + a if a.startswith("www") else a))
    for a in addresses
]

print("\nРезультат:")
for addr in new_addresses:
    print(addr)