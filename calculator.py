"""Demo quản lý mã nguồn GitLab/GitHub."""
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    if b == 0:
        raise ValueError('Cannot divide by zero')
    return a / b


if __name__ == '__main__':
    print('8 + 2 =', add(8, 2))
    print('8 - 2 =', subtract(8, 2))
    print('8 / 2 =', divide(8, 2))
