def non_empty(func):
    def wrapper():
        result = func()
        return [item for item in result if item not in ("", None)]
    return wrapper

@non_empty
def get_pages():
    return ['chapter1', '', 'contents', '', 'line1']

print(get_pages())