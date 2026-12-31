import math

A = 0.2
B = 3.1


def f(x):
    return x * x - math.sin(x)


def tabulate_for(h):
    print("Таблица значений функции y = x^2 - sin(x) (цикл for)")
    print(f"{'x':>10} | {'y(x)':>15}")
    print("-" * 30)
    steps = int((B - A) / h + 1e-9)
    total = 0.0
    count = 0
    for i in range(steps + 1):
        x = A + i * h
        if x > B + 1e-9:
            break
        y = f(x)
        print(f"{x:10.4f} | {y:15.6f}")
        total += y
        count += 1
    return count, total


def tabulate_while(h):
    print("Таблица значений функции y = x^2 - sin(x) (цикл while)")
    print(f"{'x':>10} | {'y(x)':>15}")
    print("-" * 30)
    x = A
    total = 0.0
    count = 0
    while x <= B + 1e-9:
        y = f(x)
        print(f"{x:10.4f} | {y:15.6f}")
        total += y
        count += 1
        x += h
    return count, total


try:
    h = float(input("Введите шаг h: "))
except ValueError:
    print("Ошибка: шаг должен быть числом.")
    raise SystemExit

if h <= 0:
    print("Ошибка: шаг должен быть положительным числом.")
else:
    print(f"Функция y = x^2 - sin(x) на отрезке [{A}; {B}] с шагом h = {h}")
    print()
    n_for, sum_for = tabulate_for(h)
    print()
    n_while, sum_while = tabulate_while(h)
    print()
    print(f"Количество точек: for - {n_for}, while - {n_while}")
    print(f"Сумма значений y: for - {sum_for:.6f}, while - {sum_while:.6f}")
    if n_for == n_while and abs(sum_for - sum_while) < 1e-6:
        print("Результаты вычислений совпадают.")
    else:
        print("Результаты вычислений не совпадают.")
