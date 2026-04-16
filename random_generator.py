import random

def generate_random_number(start=1, end=100):
    """Возвращает случайное целое число от start до end включительно."""
    return random.randint(start, end)

if __name__ == "__main__":
    print("Генератор случайных чисел")
    try:
        a = int(input("Введите начало диапазона: "))
        b = int(input("Введите конец диапазона: "))
        if a > b:
            a, b = b, a
        number = generate_random_number(a, b)
        print(f"Случайное число от {a} до {b}: {number}")
    except ValueError:
        print("Ошибка: введите целые числа.")