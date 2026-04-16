import random

def generate_random_number(start=1, end=100):
    return random.randint(start, end)

def generate_random_list(start=1, end=100, count=5):
    return [random.randint(start, end) for _ in range(count)]

if __name__ == "__main__":
    print("Генератор случайных чисел")
    try:
        a = int(input("Введите начало диапазона: "))
        b = int(input("Введите конец диапазона: "))
        if a > b:
            a, b = b, a
        choice = input("Сгенерировать одно число (1) или список (2)? ")
        if choice == "2":
            n = int(input("Сколько чисел сгенерировать? "))
            numbers = generate_random_list(a, b, n)
            print(f"Список из {n} случайных чисел: {numbers}")
        else:
            number = generate_random_number(a, b)
            print(f"Случайное число от {a} до {b}: {number}")
    except ValueError:
        print("Ошибка: введите целые числа.")