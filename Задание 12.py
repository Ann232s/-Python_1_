def get_frames(signal, size, overlap=0.5):
    step = int(size * (1 - overlap))
    start = 0
    while start + size <= len(signal):
        yield signal[start:start + size]
        start += step

signal = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

for frame in get_frames(signal, size=5, overlap=0.5):
    print(frame)