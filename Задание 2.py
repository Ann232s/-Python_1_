my_list = [1, 2, 3, 4, 5]
is_ford = True

for i in range(len(my_list) - 1):
    if my_list[i] >= my_list[i + 1]:
        is_ford = False

print(is_ford)