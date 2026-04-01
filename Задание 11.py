def frange(start, stop, step=0.1):
    current = start
    while current < stop:
        yield round(current, 10)
        current += step

for x in frange(1, 5, 0.1):
    print(round(x, 1))