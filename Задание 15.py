def pre_process(a=0.97):
    def decorator(func):
        def wrapper(s):
            result = []
            for i in range(len(s)):
                if i == 0:
                    result.append(s[i])
                else:
                    filtered = s[i] - a * s[i - 1]
                    result.append(filtered)
            return func(result)
        return wrapper
    return decorator

@pre_process(a=0.93)
def plot_signal(s):
    for sample in s:
        print(sample)

signal = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
plot_signal(signal)